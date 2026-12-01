---
id: fenwick-tree
title: "Introduction to Fenwick Tree (Binary Indexed Tree)"
sidebar_label: "Fenwick Tree"
sidebar_position: 1
description: "Information on Fenwick Tree (Binary Indexed Tree) Algorithm"
tags: [Algorithm, Fenwick Tree, Binary Indexed Tree]
---

# Fenwick Tree (Binary Indexed Tree)
## Overview
The Fenwick Tree, also known as a Binary Indexed Tree (BIT), is a data structure used for efficiently calculating prefix sums and updating elements. It offers a significant performance boost when dealing with cumulative frequency tables, making it ideal for scenarios where frequent updates and prefix sum queries are required.

## Video Explanation

<LiteYouTubeEmbed
  id="CWDQJGaN1gY"
  params="autoplay=1&autohide=1&showinfo=0&rel=0"
  title="Fenwick Tree or Binary Indexed Tree"
  poster="maxresdefault"
  lazyLoad={true}
  webp
/>

## Use Cases
- **Efficient Range Queries**: Commonly used in situations where range sums and point updates are frequent.
- **Inversion Counting in Arrays**: Used in competitive programming to count inversions in arrays.
- **Data Compression**: Supports cumulative frequency counting, which helps in data compression algorithms.
- **2D Queries**: Fenwick Trees can also be extended to 2D data structures, allowing applications in grid-based problems.

## Algorithm Details
### Key Concepts
1. **Binary Indexed Representation**: Fenwick Trees leverage binary representation for efficient sum and update operations.
2. **Operations**:
   - **Update**: Modify the value of a specific element.
   - **Query**: Compute the cumulative sum up to a specific index.

### Time Complexity
- Both update and query operations are `O(log N)` where `N` is the number of elements, due to the logarithmic depth of the tree.

## Pseudocode

```cpp
// Function to add 'val' to index 'i' (1-based index)
function update(i, val):
    while i <= n:
        BITree[i] += val
        i += (i & -i)

// Function to get sum from index 1 to i (1-based index)
function getSum(i):
    sum = 0
    while i > 0:
        sum += BITree[i]
        i -= (i & -i)
    return sum
```

## Example Code in C++
Here’s a C++ implementation of the Fenwick Tree:

```cpp
#include <iostream>
#include <vector>
using namespace std;

class FenwickTree {
private:
    vector<int> BITree;
    int n;

public:
    // Initialize Fenwick Tree with n elements
    FenwickTree(int size) {
        n = size;
        BITree.resize(n + 1, 0);
    }

    // Update index 'i' with value 'val'
    void update(int i, int val) {
        while (i <= n) {
            BITree[i] += val;
            i += (i & -i);
        }
    }

    // Get cumulative sum from index 1 to 'i'
    int getSum(int i) {
        int sum = 0;
        while (i > 0) {
            sum += BITree[i];
            i -= (i & -i);
        }
        return sum;
    }

    // Get sum from index 'l' to 'r'
    int rangeSum(int l, int r) {
        return getSum(r) - getSum(l - 1);
    }
};

int main() {
    FenwickTree ft(10);
    ft.update(3, 5);   // Update index 3 with +5
    ft.update(5, 2);   // Update index 5 with +2
    cout << "Sum from 1 to 5: " << ft.getSum(5) << endl;
    cout << "Range Sum from 3 to 5: " << ft.rangeSum(3, 5) << endl;
    return 0;
}
```

## Explanation of the Code
- Update Operation: Updates the tree from a specific index by propagating the change to subsequent indices using i += (i & -i).
- Query Operation: Accumulates the sum of elements up to a specific index by traversing backward using i -= (i & -i).
- Range Sum Query: To compute the sum between two indices l and r, the difference of sums up to r and l-1 is used.

## Example Walkthrough
Suppose we have an array of integers and initialize the Fenwick Tree with zeroes. For each update and query operation, the tree adjusts only the necessary indices, significantly improving efficiency.

### Understanding `i & -i` (the lowest set bit)

The hardest line in both operations is `i & -i`. In two's complement, `-i` is `~i + 1`, so every bit above the lowest `1` of `i` is flipped and the AND keeps **only the lowest set bit**. That value is exactly how many array elements `BITree[i]` covers:

| `i` | binary | `i & -i` | `BITree[i]` stores the sum of |
|-----|--------|----------|-------------------------------|
| 3 | `0011` | 1 | `a[3]` |
| 4 | `0100` | 4 | `a[1..4]` |
| 5 | `0101` | 1 | `a[5]` |
| 6 | `0110` | 2 | `a[5..6]` |
| 8 | `1000` | 8 | `a[1..8]` |

- `update` uses `i += (i & -i)` to climb to the **next node whose range also contains index `i`**.
- `getSum` uses `i -= (i & -i)` to **drop the range it just added** and jump to the block immediately before it.

### Traced Example

The program below is the same `FenwickTree` as above with the lowest-set-bit step pulled out into a named `lowbit` helper and a trace printed at every step. The arithmetic is unchanged, so it gives the same answers as the original `main`: `Sum from 1 to 5: 7` and `Range Sum from 3 to 5: 7`. It then adds two boundary checks: `getSum(0)` is the empty prefix (`0`), and updating the last index `n` touches only `BITree[n]`.

```cpp
#include <iostream>
#include <vector>
using namespace std;

class FenwickTree {
private:
    vector<int> BITree;
    int n;

    // Lowest set bit of i, e.g. lowbit(6) = 0110 & 1010 = 0010 = 2
    static int lowbit(int i) { return i & -i; }

public:
    FenwickTree(int size) {
        n = size;
        BITree.resize(n + 1, 0);
    }

    void update(int i, int val) {
        cout << "update(" << i << ", " << val << "):";
        while (i <= n) {
            BITree[i] += val;
            cout << " BITree[" << i << "]=" << BITree[i];
            i += lowbit(i);  // climb to the next range that contains i
        }
        cout << endl;
    }

    int getSum(int i) {
        int sum = 0;
        cout << "getSum(" << i << "):";
        while (i > 0) {
            sum += BITree[i];
            cout << " +BITree[" << i << "] -> " << sum;
            i -= lowbit(i);  // drop the block just added
        }
        cout << " = " << sum << endl;
        return sum;
    }

    int rangeSum(int l, int r) {
        int right = getSum(r);     // sequenced so the trace order is fixed
        int left = getSum(l - 1);
        return right - left;
    }
};

int main() {
    FenwickTree ft(10);
    ft.update(3, 5);
    ft.update(5, 2);
    // Compute first, then print, so the trace lines appear before each result
    int prefix = ft.getSum(5);
    cout << "Sum from 1 to 5: " << prefix << endl;
    int range = ft.rangeSum(3, 5);
    cout << "Range Sum from 3 to 5: " << range << endl;

    // Boundary examples
    int empty = ft.getSum(0);
    cout << "Empty prefix: " << empty << endl;
    ft.update(10, 4);
    int total = ft.getSum(10);
    cout << "Sum from 1 to 10: " << total << endl;
    return 0;
}
```

Output:

```text
update(3, 5): BITree[3]=5 BITree[4]=5 BITree[8]=5
update(5, 2): BITree[5]=2 BITree[6]=2 BITree[8]=7
getSum(5): +BITree[5] -> 2 +BITree[4] -> 7 = 7
Sum from 1 to 5: 7
getSum(5): +BITree[5] -> 2 +BITree[4] -> 7 = 7
getSum(2): +BITree[2] -> 0 = 0
Range Sum from 3 to 5: 7
getSum(0): = 0
Empty prefix: 0
update(10, 4): BITree[10]=4
getSum(10): +BITree[10] -> 4 +BITree[8] -> 11 = 11
Sum from 1 to 10: 11
```

Reading the trace:
- `update(3, 5)` visits `3 → 4 → 8` because `3 + lowbit(3) = 4`, `4 + lowbit(4) = 8`, and `8 + 8 = 16 > 10` stops the loop.
- `update(5, 2)` visits `5 → 6 → 8`, so `BITree[8]` becomes `5 + 2 = 7` (it covers `a[1..8]`).
- `getSum(5)` reads only two nodes: `BITree[5]` (covers `a[5]`) and `BITree[4]` (covers `a[1..4]`), giving `2 + 5 = 7`.
- `getSum(0)` never enters the loop, so the empty prefix is `0`. `update(10, 4)` stops immediately because `10 + lowbit(10) = 12 > n`.

## Real-World Example
In competitive programming and applications dealing with real-time data processing, such as live leaderboard rankings or real-time transaction data, Fenwick Trees provide a fast and memory-efficient way to maintain cumulative values.
