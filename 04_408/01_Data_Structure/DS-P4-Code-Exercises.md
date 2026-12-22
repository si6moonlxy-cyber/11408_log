---
type: working-note
subject: 数据结构
course: 22408
source: 个人手稿与课程笔记
status: active
part: 4
tags: [数据结构, 基础阶段, 排序, 代码, 习题]
aliases: [数据结构排序代码与习题]
---

# 数据结构 P4｜第 8 章：排序｜代码与习题

代码按[[DS-P4-Knowledge#1. 内部排序（Internal Sorting）速查表|内部排序速查表]]的顺序排列，均为升序参考片段。直接插入的哨兵版、希尔和堆排序沿用手稿的 **1 起始下标**，数据在 `a[1..n]`，`a[0]` 用于暂存。其余数组使用 0 起始下标。

## 1. 直接插入排序（Insertion Sort）

i 负责摸牌，j 向左找牌位。先暂存 `a[i]`，然后只移动严格大于它的元素。j 到 0 时与哨兵自身比较，条件自然为假。

```c
void insertion_sort(int a[], int n) {
    for (int i = 2; i <= n; ++i) {
        if (a[i] >= a[i - 1]) continue;
        a[0] = a[i];
        int j = i - 1;
        while (a[j] > a[0]) {
            a[j + 1] = a[j];
            --j;
        }
        a[j + 1] = a[0]; // j 是最后一个无需后移的位置。
    }
}
```

### 无哨兵时，为什么要把 `j >= 0` 写在左边？

12 月 21 日复习题中，数据从 `a[0]` 开始。若待插入的数比整个有序前缀都小，移走首元素后，带符号的下标 `j` 会减到 -1。

```c
int temp = a[i];
int j = i - 1;
while (j >= 0 && a[j] > temp) {
    a[j + 1] = a[j];
    --j;
}
a[j + 1] = temp;
```

**C 的短路求值**保证 `&&` 先检查左侧。此时 `j >= 0` 为假，右侧的 `a[j] > temp` 不会执行，循环结束后恰好把 `temp` 写入 `a[0]`。若颠倒两个条件，就会先读取 `a[-1]`，造成越界访问。

## 2. 希尔排序（Shellsort）

手稿有两种遍历方式。一种让 i 逐个扫描下标，处理到哪个组就插哪个组。另一种显式枚举各组首下标，再按增量走完整组。下面保留后一种思路，便于按组手推。红笔补充了前一种写法从 `g+1` 开始的边界。显式分组版本的写回位置由内层扫描变量 k 决定，是 **`k+g`**。

```c
void shell_sort(int a[], int n) {
    for (int g = n / 2; g > 0; g /= 2) {
        for (int first = 1; first <= g; ++first) {
            for (int j = first + g; j <= n; j += g) {
                a[0] = a[j];
                int k = j - g;
                while (k >= first && a[k] > a[0]) {
                    a[k + g] = a[k];
                    k -= g;
                }
                a[k + g] = a[0]; // 写回本组腾出的位置。
            }
        }
    }
}
```

## 3. 冒泡排序（Bubble Sort）

### 从右向左扫描时 j 应在哪里停止

按手稿从右往左扫，i 是本趟要归位的左端下标。红笔订正的 `j > i` 保证最后一对 `a[i]`、`a[i+1]` 也会比较。没有发生交换时，当前序列已经有序。

```c
#include <stdbool.h>

void bubble_sort(int a[], int n) {
    for (int i = 0; i < n - 1; ++i) {
        bool swapped = false;
        for (int j = n - 1; j > i; --j) {
            if (a[j - 1] > a[j]) {
                int temp = a[j - 1];
                a[j - 1] = a[j];
                a[j] = temp;
                swapped = true;
            }
        }
        if (!swapped) break;
    }
}
```

## 4. 快速排序（Quicksort）

首元素作枢轴（pivot），先给左端留坑，从右找小值，再从左找大值。红笔标注的 `>=` 和 `<=` 让扫描遇到同键时仍能前进。闭区间 `[low, high]` 至多一个元素时直接返回，枢轴归位后把它排除在两次递归之外。

```c
static int partition(int a[], int low, int high) {
    int pivot = a[low];
    while (low < high) {
        while (low < high && a[high] >= pivot) --high;
        a[low] = a[high]; // 小值填左坑。
        while (low < high && a[low] <= pivot) ++low;
        a[high] = a[low]; // 大值填右坑。
    }
    a[low] = pivot;
    return low;
}

void quick_sort(int a[], int low, int high) {
    if (low >= high) return;
    int p = partition(a, low, high);
    quick_sort(a, low, p - 1);
    quick_sort(a, p + 1, high);
}
```

## 5. 简单选择排序（Selection Sort）

`min_pos` 保存最小元素的下标。先扫完未排序区间，再交换一次。已排序输入也会完成所有扫描，共比较 $n(n-1)/2$ 次。

```c
void selection_sort(int a[], int n) {
    for (int i = 0; i < n - 1; ++i) {
        int min_pos = i;
        for (int j = i + 1; j < n; ++j) {
            if (a[j] < a[min_pos]) min_pos = j;
        }
        if (min_pos != i) {
            int temp = a[i];
            a[i] = a[min_pos];
            a[min_pos] = temp;
        }
    }
}
```

## 6. 堆排序（Heapsort）

大根堆的根在 `a[1]`。下沉时把原根暂存在 `a[0]`，每轮都用它和较大的孩子比较。移动孩子后，`a[root]` 代表还需要填的位置。建堆从最后一个非叶结点开始，取出最大值后只调整尚在堆内的前缀。

```c
static void sift_down(int a[], int root, int len) {
    a[0] = a[root];
    while (root <= len / 2) {
        int child = 2 * root;
        if (child < len && a[child + 1] > a[child]) ++child;
        if (a[0] >= a[child]) break;
        a[root] = a[child];
        root = child;
    }
    a[root] = a[0];
}

void heap_sort(int a[], int n) {
    for (int i = n / 2; i >= 1; --i) sift_down(a, i, n);
    for (int end = n; end > 1; --end) {
        int temp = a[1]; // 堆顶是 a[1]，a[0] 是暂存位。
        a[1] = a[end];
        a[end] = temp;
        sift_down(a, 1, end - 1);
    }
}
```

复习堆的运算时，插入把记录放到堆尾，再与父结点比较并上浮。删除堆顶用堆尾补到根，缩小有效长度，再下沉。

## 7. 二路归并排序（Two-way Merge Sort）

用一份长度至少为 n 的辅助数组 `buf` 存两段当前的值。i、j 分别取两段的首个未写回元素，k 指向输出位置。正式笔记的 <= 在同键时先取左段，草稿中的 < 会让右段同键先出，因此参考片段按正式笔记写。

```c
static void merge_runs(int a[], int buf[], int low, int mid, int high) {
    for (int k = low; k <= high; ++k) buf[k] = a[k];

    int i = low, j = mid + 1, k = low;
    while (i <= mid && j <= high) {
        if (buf[i] <= buf[j]) a[k++] = buf[i++];
        else a[k++] = buf[j++];
    }
    while (i <= mid) a[k++] = buf[i++];
    while (j <= high) a[k++] = buf[j++];
}

void merge_sort(int a[], int buf[], int low, int high) {
    if (low >= high) return;
    int mid = low + (high - low) / 2;
    merge_sort(a, buf, low, mid);
    merge_sort(a, buf, mid + 1, high);
    merge_runs(a, buf, low, mid, high);
}
```

## 8. 基数排序（Radix Sort）

用已有链式结点实现手稿中的低位优先分配与收集。每个桶维护队首和队尾。按当前位尾插，按桶号把非空链从小到大接起来。这里对非负整数按十进制处理。

```c
#include <stddef.h>

typedef struct RadixNode {
    unsigned key;           // 非负整数关键字。
    struct RadixNode *next; // 原表与各桶复用此指针。
} RadixNode;

RadixNode *radix_sort(RadixNode *list) {
    unsigned largest = 0;
    for (RadixNode *p = list; p != NULL; p = p->next) {
        if (p->key > largest) largest = p->key;
    }
    for (unsigned place = 1; largest / place > 0;) {
        RadixNode *head[10] = {NULL}, *tail[10] = {NULL};
        while (list != NULL) {
            RadixNode *p = list;
            list = p->next;
            unsigned digit = (p->key / place) % 10;
            p->next = NULL;
            if (tail[digit] != NULL) tail[digit]->next = p;
            else head[digit] = p;
            tail[digit] = p;
        }

        RadixNode **join = &list;
        for (int digit = 0; digit < 10; ++digit) {
            if (head[digit] == NULL) continue;
            *join = head[digit];
            join = &tail[digit]->next;
        }
        if (largest / place < 10) break; // 已处理最高位。
        place *= 10;
    }
    return list;
}
```

## 9. 计数排序（Counting Sort）

调用者按输入最小值 min 和最大值 max 准备 `K=max−min+1` 个计数槽、n 个输出位置，三个数组互不重叠。需要保证关键字偏移量和 K 可用 int 表示。累加后 `count[b]` 是小于或等于对应值的记录数。倒序读取并先减一，再写入输出。

```c
void counting_sort(const int a[], int n, int min, int range,
                   int count[], int result[]) {
    for (int b = 0; b < range; ++b) count[b] = 0;
    for (int i = 0; i < n; ++i) ++count[a[i] - min];
    for (int b = 1; b < range; ++b) count[b] += count[b - 1];
    for (int i = n - 1; i >= 0; --i) {
        int b = a[i] - min;
        result[--count[b]] = a[i]; // 从同键的最后一个空位向左填。
    }
}
```

## 10. 外部排序手推（External Sorting）

**初始段怎么数。** 按固定容量 W 分块排序时，n 条记录形成 $\lceil n/W\rceil$ 个初始段。置换选择要逐条模拟「输出最小可选值 → 补一个新值 → 判断能否续在本段」，段长可以不同。

### 用三路归并（Three-Way Merge）处理长度为 2、3、5、7 的四段

**补充示例。** 3 路归并，初始段块数为 2、3、5、7。四个实段要补一个 0 权虚段，使叶数减一可被 2 整除。先合并 0、2、3 得 5，再合并 5、5、7 得 17。带权路径长度为 5+17=22，在[[DS-P4-Knowledge#最佳归并树与带权路径长度|按块计数模型]]下，归并阶段共读写 44 次。
