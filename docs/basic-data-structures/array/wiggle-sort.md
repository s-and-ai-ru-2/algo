---
id: wiggle-sort
title: Wiggle Sort Algorithm
sidebar_label: Wiggle Sort
sidebar_position: 10
description: "An optimized O(N) single-pass algorithm to sort an array into a wave-like pattern."
tags: [array, java, dsa, algorithms, sorting]
---

# Wiggle Sort

Wiggle Sort is an algorithm that reorders an array such that the elements alternate between being smaller and larger than their adjacent elements. The final array satisfies the condition: `arr[0] <= arr[1] >= arr[2] <= arr[3]...`

## Video Explanation

<LiteYouTubeEmbed
  id="vGsyTE4s34w"
  params="autoplay=1&autohide=1&showinfo=0&rel=0"
  title="Wiggle Sort - Leetcode 280 - Python"
  poster="maxresdefault"
  lazyLoad={true}
  webp
/>

## Characteristics
- **Time Complexity:** $O(N)$. The array is traversed exactly once, swapping adjacent elements if they violate the wiggle condition.
- **Space Complexity:** $O(1)$, as the sorting is done entirely in-place.

## Java Implementation

```java
public class WiggleSort {

    /**
     * Sorts the array in-place into a wiggle pattern.
     * @param nums the array of integers to be wiggle sorted.
     */
    public static void sort(int[] nums) {
        // Defensive check to prevent NullPointerException
        if (nums == null || nums.length <= 1) {
            return; 
        }

        for (int i = 0; i < nums.length - 1; i++) {
            // If index is even, current element should be <= next element
            // If index is odd, current element should be >= next element
            if ((i % 2 == 0) ? nums[i] > nums[i + 1] : nums[i] < nums[i + 1]) {
                swap(nums, i, i + 1);
            }
        }
    }

    private static void swap(int[] nums, int i, int j) {
        int temp = nums[i];
        nums[i] = nums[j];
        nums[j] = temp;
    }
}
```

## Worked Example

The driver below calls `WiggleSort.sort` from the implementation above on the classic input `[3, 5, 2, 1, 6, 4]`, then on a few boundary inputs that the defensive check and the `<=` / `>=` conditions are designed for.

```java
import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        int[] nums = {3, 5, 2, 1, 6, 4};
        WiggleSort.sort(nums);
        System.out.println(Arrays.toString(nums));

        // Boundary examples
        int[] empty = {};
        WiggleSort.sort(empty);
        System.out.println(Arrays.toString(empty));

        int[] single = {7};
        WiggleSort.sort(single);
        System.out.println(Arrays.toString(single));

        int[] pair = {2, 1};
        WiggleSort.sort(pair);
        System.out.println(Arrays.toString(pair));

        int[] equal = {1, 1, 1};
        WiggleSort.sort(equal);
        System.out.println(Arrays.toString(equal));

        WiggleSort.sort(null); // returns without throwing
        System.out.println("null handled");
    }
}
```

Output:

```text
[3, 5, 1, 6, 2, 4]
[]
[7]
[1, 2]
[1, 1, 1]
null handled
```

### Step-by-step derivation

For `[3, 5, 2, 1, 6, 4]` the loop runs for `i = 0` to `i = 4` (`nums.length - 1 = 5` comparisons). At an **even** `i` the pair must satisfy `nums[i] <= nums[i + 1]`; at an **odd** `i` it must satisfy `nums[i] >= nums[i + 1]`. When the pair breaks its rule, `swap(nums, i, i + 1)` exchanges the two array cells in place (`temp = nums[i]; nums[i] = nums[j]; nums[j] = temp`).

| `i` | parity | pair compared | rule | violated? | array after this step |
|-----|--------|---------------|------|-----------|-----------------------|
| 0 | even | `3, 5` | `3 <= 5` | no | `[3, 5, 2, 1, 6, 4]` |
| 1 | odd | `5, 2` | `5 >= 2` | no | `[3, 5, 2, 1, 6, 4]` |
| 2 | even | `2, 1` | `2 <= 1` | yes, swap | `[3, 5, 1, 2, 6, 4]` |
| 3 | odd | `2, 6` | `2 >= 6` | yes, swap | `[3, 5, 1, 6, 2, 4]` |
| 4 | even | `2, 4` | `2 <= 4` | no | `[3, 5, 1, 6, 2, 4]` |

Final result: `3 <= 5 >= 1 <= 6 >= 2 <= 4`.

Why a single pass is enough: a swap at position `i` only ever moves a **smaller** value left at an even index or a **larger** value left at an odd index, so the pair `(i - 1, i)` that was already correct stays correct. For example, at `i = 3` the swap puts `6` at index 3; index 2 holds `1`, and `1 <= 6` still holds.

Boundary cases: `[]`, `[7]` and `null` return immediately because of the `nums.length <= 1` guard. `[2, 1]` needs one swap. `[1, 1, 1]` is already valid because the rules use `<=` and `>=`, so equal neighbours are never swapped.
