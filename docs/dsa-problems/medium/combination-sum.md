---
id: combination-sum
title: Combination Sum
sidebar_label: Combination Sum
description: Solving the Combination Sum problem using a recursive backtracking approach.
tags:
  - DSA
  - leetcode
  - array
  - backtracking
  - recursion
companies:
  - Amazon
---

## Description:

Given an array of **distinct** integers `candidates` and a target integer `target`, return a list of all **unique combinations** of `candidates` where the chosen numbers sum to `target`. You may return the combinations in any order.

The **same** number may be chosen from `candidates` an **unlimited number of times**. Two combinations are unique if the frequency of at least one of the chosen numbers is different.

The test cases are generated such that the number of unique combinations that sum up to `target` is less than `150` combinations for the given input.

**Example 1:**

Input: `candidates = [2,3,6,7], target = 7`
Output: `[[2,2,3],[7]]`
**Explanation:**
2 and 3 are candidates, and 2 + 2 + 3 = 7. Note that 2 can be used multiple times.
7 is a candidate, and 7 = 7.
These are the only two combinations.

**Example 2:**

Input: `candidates = [2,3,5], target = 8`
Output: `[[2,2,2,2],[2,3,3],[3,5]]`

**Example 3:**

Input: `candidates = [2], target = 1`
Output: `[]`

## Video Explanation

<LiteYouTubeEmbed
  id="OyZFFqQtu98"
  params="autoplay=1&autohide=1&showinfo=0&rel=0"
  title="L8. Combination Sum | Recursion | Leetcode | C++ | Java"
  lazyLoad={true}
  webp
/>

---

## Approaches:

### 1. Recursive Backtracking

Since we need to find *all* possible combinations that meet a specific condition, **Backtracking** is the most natural and optimal approach. At each step, we make a decision: we can either include the current candidate number in our combination, or skip it and move on to the next candidate.

1. **State:** We need to keep track of the current index we are exploring in the `candidates` array, the current combination of numbers we've chosen, and the `remaining_target` we are trying to reach.
2. **Base Cases:**
   - If `remaining_target == 0`, we found a valid combination! Add a copy of the current combination to our results.
   - If `remaining_target < 0` or we have explored all candidates (`index >= candidates.length`), this path is invalid, so we return and stop exploring.
3. **Recursive Step (Choices):**
   - **Include:** Add the candidate at the current index to our combination and make a recursive call. Crucially, we *do not* increment the index, because we are allowed to use the same candidate an unlimited number of times. We subtract the candidate's value from the `remaining_target`.
   - **Backtrack:** After returning from the "include" recursive call, we pop the last candidate out of our current combination to undo the choice.
   - **Skip:** Make a recursive call where we skip the current candidate by incrementing the index, keeping the `remaining_target` the same.

### Complexity
* **Time Complexity:** $O(2^{T/M})$ where $T$ is the target value and $M$ is the minimum value in the `candidates` array. In the worst case, the recursion tree can branch out exponentially, bounded by the maximum possible depth of $T/M$.
* **Space Complexity:** $O(T/M)$ for the auxiliary recursion stack space. The longest possible combination (and thus the deepest recursion tree) occurs when we repeatedly pick the smallest element.

---

### Worked Example Trace

**Input:** `candidates = [2, 3, 6, 7]`, `target = 7`

The backtracking tree explores two choices at every node — *include* the current candidate (staying at the same index so it can be reused) or *skip* it (advancing the index). Key intermediate states are shown below:

| Call | index | remaining\_target | current\_combo | Action |
|------|-------|-------------------|----------------|--------|
| `backtrack(0, [], 7)` | 0 (val=2) | 7 | `[]` | Include 2 → recurse |
| `backtrack(0, [2], 5)` | 0 (val=2) | 5 | `[2]` | Include 2 → recurse |
| `backtrack(0, [2,2], 3)` | 0 (val=2) | 3 | `[2,2]` | Include 2 → recurse |
| `backtrack(0, [2,2,2], 1)` | 0 (val=2) | 1 | `[2,2,2]` | Include 2 → remaining=−1, **prune** |
| *(back to [2,2,2])* | 0 | 1 | `[2,2,2]` | Skip → `backtrack(1, [2,2,2], 1)` |
| `backtrack(1, [2,2,2], 1)` | 1 (val=3) | 1 | `[2,2,2]` | Include 3 → remaining=−2, **prune**; skip → all pruned |
| *(back to [2,2])* | 0 | 3 | `[2,2]` | Skip → `backtrack(1, [2,2], 3)` |
| `backtrack(1, [2,2], 3)` | 1 (val=3) | 3 | `[2,2]` | Include 3 → remaining=0, **✓ record `[2,2,3]`** |
| … | … | … | … | Further exploration finds `[7]` |

**Output:** `[[2, 2, 3], [7]]` ✓

> **Key insight – why `index` is not incremented on "include":** passing the same `index` back into the recursive call lets a candidate be chosen multiple times. A one-operation mutant that passes `index + 1` instead prevents reuse, so `[2, 2, 3]` is never found and the output becomes only `[[7]]`. The worked example immediately exposes this bug.

---

### Boundary Example

**Input:** `candidates = [2]`, `target = 1`

The only candidate is `2`, which already exceeds the target. On the very first call `backtrack(0, [], 1)`:
- Include 2 → `remaining_target = 1 − 2 = −1 < 0` → **prune**.
- Skip → `index = 1 ≥ len(candidates) = 1` → **prune**.

**Output:** `[]` — an empty result, consistent with the documented contract.

---

## Solutions

<Tabs groupId="programming-language">
  <TabItem value="cpp" label="C++" default>

```cpp
class Solution {
public:
    void backtrack(vector<int>& candidates, int target, vector<vector<int>>& res, vector<int>& current, int index) {
        // Base Cases
        if (target == 0) {
            res.push_back(current);
            return;
        }
        if (target < 0 || index >= candidates.size()) {
            return;
        }
        
        // Choice 1: Include the current candidate
        current.push_back(candidates[index]);
        backtrack(candidates, target - candidates[index], res, current, index);
        
        // Backtrack
        current.pop_back();
        
        // Choice 2: Skip the current candidate and move to the next
        backtrack(candidates, target, res, current, index + 1);
    }
    
    vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
        vector<vector<int>> res;
        vector<int> current;
        backtrack(candidates, target, res, current, 0);
        return res;
    }
};
```

  </TabItem>
  <TabItem value="java" label="Java">

```java
import java.util.ArrayList;
import java.util.List;

class Solution {
    public void backtrack(int[] candidates, int target, List<List<Integer>> res, List<Integer> current, int index) {
        // Base Cases
        if (target == 0) {
            res.add(new ArrayList<>(current));
            return;
        }
        if (target < 0 || index >= candidates.length) {
            return;
        }
        
        // Choice 1: Include the current candidate
        current.add(candidates[index]);
        backtrack(candidates, target - candidates[index], res, current, index);
        
        // Backtrack
        current.remove(current.size() - 1);
        
        // Choice 2: Skip the current candidate and move to the next
        backtrack(candidates, target, res, current, index + 1);
    }
    
    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        List<List<Integer>> res = new ArrayList<>();
        backtrack(candidates, target, res, new ArrayList<>(), 0);
        return res;
    }
}
```

  </TabItem>
  <TabItem value="python" label="Python">

```python
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []
        
        def backtrack(index, current_combo, remaining_target):
            # Base Cases
            if remaining_target == 0:
                res.append(current_combo.copy())
                return
            if remaining_target < 0 or index >= len(candidates):
                return
            
            # Choice 1: Include the current candidate
            current_combo.append(candidates[index])
            backtrack(index, current_combo, remaining_target - candidates[index])
            
            # Backtrack
            current_combo.pop()
            
            # Choice 2: Skip the current candidate and move to the next
            backtrack(index + 1, current_combo, remaining_target)
            
        backtrack(0, [], target)
        return res
```

  </TabItem>
  <TabItem value="javascript" label="JavaScript">

```javascript
/**
 * @param {number[]} candidates
 * @param {number} target
 * @return {number[][]}
 */
const combinationSum = function(candidates, target) {
    const res = [];
    
    const backtrack = (index, currentCombo, remainingTarget) => {
        // Base Cases
        if (remainingTarget === 0) {
            res.push([...currentCombo]);
            return;
        }
        if (remainingTarget < 0 || index >= candidates.length) {
            return;
        }
        
        // Choice 1: Include the current candidate
        currentCombo.push(candidates[index]);
        backtrack(index, currentCombo, remainingTarget - candidates[index]);
        
        // Backtrack
        currentCombo.pop();
        
        // Choice 2: Skip the current candidate and move to the next
        backtrack(index + 1, currentCombo, remainingTarget);
    };
    
    backtrack(0, [], target);
    return res;
};
```

  </TabItem>
</Tabs>
