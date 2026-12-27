"""Prepare and install reviewed WebP archives for new screenshot batches."""
import argparse
from hashlib import sha256
from io import BytesIO
from pathlib import Path, PurePosixPath
import os
import shutil
import subprocess
import tempfile
from zipfile import ZIP_STORED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "00_Assets/screenshots"


def digest(path):
    h = sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def new_batch(path):
    path = path.resolve(strict=True)
    if not path.is_relative_to(ASSETS) or path.suffix.lower() != ".zip":
        raise ValueError("仅处理 00_Assets/screenshots 下的新 ZIP")
    tracked = subprocess.check_output(
        ["git", "ls-files", "-z", "--", path.relative_to(ROOT).as_posix()], cwd=ROOT
    )
    if tracked:
        raise ValueError("已跟踪或已暂存，停止处理。新包请先取消暂存。")
    return path


def encode(source, target, lossless_names, all_lossless):
    from PIL import Image, ImageOps

    names = set()
    rows = []
    with ZipFile(source) as src, ZipFile(target, "w", ZIP_STORED) as dst:
        for entry in src.infolist():
            if entry.is_dir():
                continue
            name = entry.filename
            p = PurePosixPath(name)
            out = p.with_suffix(".webp").as_posix()
            if (p.is_absolute() or ".." in p.parts or "\\" in name or ":" in name
                    or any(c in name for c in "\n\r|`") or out.casefold() in names):
                raise ValueError(f"路径异常或转码后重名：{name}")
            names.add(out.casefold())
            if p.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
                raise ValueError(f"发现非支持文件，整包停止：{name}")
            raw = src.read(entry)
            with Image.open(BytesIO(raw)) as img:
                if img.format not in {"JPEG", "PNG", "WEBP"} or getattr(img, "n_frames", 1) != 1:
                    raise ValueError(f"仅支持单帧 JPG、PNG、WebP：{name}")
                exact = all_lossless or name in lossless_names or img.format != "JPEG"
                mode = "RGBA" if "A" in img.getbands() or "transparency" in img.info else "RGB"
                original = ImageOps.exif_transpose(img).convert(mode)
                if img.format == "WEBP":
                    data, label = raw, "WebP 原样"
                else:
                    buf = BytesIO()
                    original.save(buf, "WEBP", lossless=exact, quality=85, method=4,
                                  exact=True, icc_profile=img.info.get("icc_profile", b""))
                    data = buf.getvalue()
                    label = "无损" if exact else "Q85"
                with Image.open(BytesIO(data)) as check:
                    decoded = ImageOps.exif_transpose(check).convert(mode)
                    if decoded.size != original.size or check.format != "WEBP":
                        raise ValueError(f"方向或尺寸异常：{name}")
                    if exact and decoded.tobytes() != original.tobytes():
                        raise ValueError(f"像素核对失败：{name}")
                dst.writestr(out, data)
                rows.append(f"| `{name}` | `{out}` | {label} |")
                lossless_names.discard(name)
    if not rows or lossless_names:
        raise ValueError(f"空包或未找到指定的无损条目：{lossless_names}")
    with ZipFile(target) as check:
        if len(check.infolist()) != len(rows) or check.testzip():
            raise ValueError("ZIP 数量或 CRC 校验失败")
    return rows


def backup_folder(path, fingerprint):
    folder = (ROOT.parent / (ROOT.name + "-originals") /
              path.relative_to(ASSETS) / fingerprint).resolve()
    if folder.is_relative_to(ROOT):
        raise ValueError("备份必须在仓库外")
    return folder


def prepare(path, args):
    fingerprint = digest(path)
    folder = backup_folder(path, fingerprint)
    folder.mkdir(parents=True, exist_ok=True)
    backup = folder / path.name
    if not backup.exists():
        with path.open("rb") as src, backup.open("xb") as dst:
            shutil.copyfileobj(src, dst)
    if backup.resolve().is_relative_to(ROOT) or digest(backup) != fingerprint:
        raise ValueError("原件备份校验失败")
    print("原件", backup)
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        target = Path(tmp) / path.name
        rows = encode(backup, target, set(args.lossless), args.all_lossless)
        preview = folder / ("review-" + digest(target) + ".zip")
        os.replace(target, preview)
    before, after = backup.stat().st_size, preview.stat().st_size
    report = [f"### WebP 归档 · {path.name}", "",
              f"{len(rows)} 张，{before} → {after} 字节，节省 {1-after/before:.1%}。",
              "", f"原件 SHA-256 `{fingerprint}`", "",
              f"归档 SHA-256 `{digest(preview)}`", "",
              "| 原文件 | ZIP 内文件 | 编码 |", "|---|---|---|", *rows]
    preview.with_suffix(".md").write_bytes(("\n".join(report)+"\n").encode())
    print(report[2], "\n预览", preview)

def install(path, preview):
    preview = preview.resolve(strict=True)
    fingerprint = digest(path)
    folder = backup_folder(path, fingerprint)
    if (preview.parent != folder
            or digest(folder / path.name) != fingerprint
            or preview.name != "review-" + digest(preview) + ".zip"):
        raise ValueError("原件、备份或预览包已变化，请重新生成预览")
    if preview.stat().st_size >= path.stat().st_size:
        raise ValueError("未节省空间，保留原包并报告")
    manifest = path.with_name("manifest.md")
    report = preview.with_suffix(".md").read_bytes()
    old = manifest.read_bytes() if manifest.exists() else b""
    if report.splitlines()[0] in old.splitlines():
        raise ValueError("清单已有此批次的 WebP 记录，请先核对")
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        candidate = Path(tmp) / "archive.tmp"
        updated = Path(tmp) / "manifest.tmp"
        shutil.copyfile(preview, candidate)
        if "review-" + digest(candidate) + ".zip" != preview.name:
            raise ValueError("复制校验失败")
        updated.write_bytes(old.rstrip(b"\r\n") + (b"\n\n" if old else b"") + report)
        if digest(new_batch(path)) != fingerprint or (manifest.read_bytes() if manifest.exists() else b"") != old:
            raise ValueError("工作区已变化，停止替换")
        os.replace(candidate, path)
        try:
            os.replace(updated, manifest)
        except OSError:
            shutil.copyfile(folder / path.name, candidate)
            os.replace(candidate, path)
            raise
    print("已替换并追加清单", path, manifest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--lossless", action="append", default=[], metavar="ZIP_MEMBER")
    options.add_argument("--all-lossless", action="store_true")
    options.add_argument("--install-reviewed", type=Path, metavar="PREVIEW")
    args = parser.parse_args()
    path = new_batch(args.archive)
    if args.install_reviewed:
        install(path, args.install_reviewed)
    else:
        prepare(path, args)


if __name__ == "__main__":
    main()
