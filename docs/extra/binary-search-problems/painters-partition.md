---
id: painters-partition
title: "Painter's Partition Problem"
sidebar_label: "Binary Search"
sidebar_position: 2
description: "Solving the Painter's Partition Problem using Binary Search on the answer space."
tags: [Algorithm, Problem, Binary Search]
---

## Problem - Statement
- You are given an array of N boards, where each element represents the length of a board.
- You have M painters available to paint these boards.
- Each painter takes 1 unit of time to paint 1 unit of board length.
🎯 The Goal
- Minimize the maximum time taken by any painter to finish the job, given that boards must be assigned in a continuous manner.

## Video Explanation

<LiteYouTubeEmbed
  id="YTTdLgyqOLY"
  params="autoplay=1&autohide=1&showinfo=0&rel=0"
  title="Lecture 15: Book Allocation Problem || Aggressive Cows Problem || Binary Search Advanced Problems"
  poster="maxresdefault"
  lazyLoad={true}
  webp
/>

## Why Binary Search
- The answer (minimum time) lies within a defined, sorted range.
- **Monotonicity**: If a job can be done in time $T$, it can definitely be done in any time greater than $T$.
- **Efficiency**: Instead of checking every possible time, we use Binary Search to find the optimal limit in $O(log(Range))$.

## Code Implementation
```Cpp
#include <iostream>
#include <vector>
#include <numeric>
#include <algorithm>
using namespace std;

// This function checks if the configuration is possible for a given max time
bool isPossible(vector<int> &boards, int n, int m, int maxAllowedTime) {
    int paintersCount = 1;
    int currentTime = 0;

    // Invariant before each board: currentTime is the sum assigned to the active painter's
    // contiguous suffix; paintersCount is the greedy number of painters needed for the prefix.
    for (int i = 0; i < n; i++) {
        if (boards[i] > maxAllowedTime) return false;
        if (currentTime + boards[i] <= maxAllowedTime) {
            currentTime += boards[i];
        } else {
            paintersCount++;
            currentTime = boards[i];
        }
    }
    return paintersCount <= m;
}

int minTimeToPaint(vector<int> &boards, int n, int m) {
    int sum = 0, maxVal = 0;
    for (int length : boards) {
        sum += length;
        maxVal = max(maxVal, length);
    }

    int start = maxVal, end = sum, ans = -1;

    while (start <= end) {
        int mid = start + (end - start) / 2;

        if (isPossible(boards, n, m, mid)) {
            ans = mid;
            end = mid - 1; // Try to find a smaller maximum
        } else {
            start = mid + 1; // Increase limit to make it possible
        }
    }
    return ans;
}

bool checkCase(const string &name, vector<int> boards, int painters, int expected) {
    int result = minTimeToPaint(boards, boards.size(), painters);
    cout << name << ": " << result << "\n";
    return result == expected;
}

int main() {
    bool passed = true;

    // Original worked example: contiguous groups [40] and [30, 10, 20] need 60 time.
    vector<int> worked = {40, 30, 10, 20};
    passed &= checkCase("worked example", worked, 2, 60);

    // Smallest valid input: one board and one painter.
    passed &= checkCase("single-board boundary", {1}, 1, 1);
    passed &= checkCase("one painter", {5, 5, 5}, 1, 15);
    passed &= checkCase("two painters", {5, 5, 5}, 2, 10);
    passed &= checkCase("one per board", {1, 2, 3}, 3, 3);
    passed &= checkCase("uneven boards", {2, 4, 6}, 2, 6);
    passed &= checkCase("two boards, one painter", {2, 7}, 1, 9);

    cout << "limit 50 feasible: "
         << (isPossible(worked, worked.size(), 2, 50) ? "true" : "false") << "\n";
    cout << "limit 60 feasible: "
         << (isPossible(worked, worked.size(), 2, 60) ? "true" : "false") << "\n";
    return passed ? 0 : 1;
}
```

### Greedy Invariant and Boundary Check

Before processing board `i`, `currentTime` is the total length of the active painter's contiguous suffix from the processed prefix, and `paintersCount` is the number of greedy contiguous groups needed for that prefix under the current limit. If the next board would exceed the limit, starting a new painter keeps every group within the limit; for nonnegative board lengths, this greedy choice uses the fewest painters for that limit.

For the worked input `[40, 30, 10, 20]` with limit `50`, the state moves from `(painters=1, currentTime=40)` to `(2, 30)`, then `(2, 40)`, then `(3, 20)`. Three painters are needed, so limit `50` is infeasible with two painters. At limit `60`, the final state is `(2, 60)`, so the limit is feasible. The smallest valid instance, one board of length `1` and one painter, returns `1`; the precondition is a non-empty list of nonnegative lengths and at least one painter.

The compiled example also checks six bounded variations in `main`, including the one-board boundary, one painter, two painters, and one painter per board.

```text
worked example: 60
single-board boundary: 1
one painter: 15
two painters: 10
one per board: 3
uneven boards: 6
two boards, one painter: 9
limit 50 feasible: false
limit 60 feasible: true
```

## Key Logic
- **Continuous Assignment**: Unlike the Aggressive Cows problem, the boards must be picked in the order they appear in the array.
- **Search Range**: The minimum possible time is the largest single board (max(arr)), and the maximum is the sum of all boards (sum(arr)).
- **IsPossible Function**: A greedy check to see how many painters are required if no painter can exceed mid time.
- **Time Complexity**: $O(N * log(Sum of lengths))$, where $N$ is the number of boards and the range is the total length.
