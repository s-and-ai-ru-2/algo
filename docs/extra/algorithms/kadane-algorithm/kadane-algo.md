---
id: kadanes-algorithm
sidebar_position: 16
title: "Kadane's Algorithm"
sidebar_label: Maximum Subarray Sum
---

### Definition:

Kadane's Algorithm is an efficient algorithm to find the maximum sum of a contiguous subarray in an array of integers. It operates by iterating through the array while keeping track of the current subarray sum and the maximum sum encountered so far.

### Video Explanation 

<LiteYouTubeEmbed
  id="AHZpyENo7k4"
  params="autoplay=1&autohide=1&showinfo=0&rel=0"
  title="Kadane's Algorithm | Maximum Subarray Sum | Finding and Printing"
  lazyLoad={true}
  webp
/>

### Characteristics:

- **Single-Pass Algorithm**:  
  The algorithm processes the array in a single pass:
  - It iteratively updates the maximum sum of the subarray ending at each position.
- **Linear Time Complexity**:  
  The algorithm runs in O(N) time, where N is the number of elements in the array.
- **Constant Space Complexity**:  
  It only requires a few extra variables, resulting in O(1) space complexity.

### Time Complexity:

- **Best Case: $O(N)$**  
  The algorithm processes each element once during the traversal.
- **Average Case: $O(N)$**  
  It consistently runs in linear time for any arrangement of elements.
- **Worst Case: $O(N)$**  
  Regardless of the input distribution, the time complexity remains linear.

### Space Complexity:

- **Space Complexity: $O(1)$**  
  The algorithm uses a constant amount of extra space.

### Approach:

The algorithm follows these steps:

1. **Initialization**:
   - Initialize two variables `max_current` and `max_global` with the value of the first element.
2. **Traverse the Array**:
   - For each element (starting from the second), update `max_current` as the maximum of the current element or the sum of `max_current` and the current element.
   - Update `max_global` to be the maximum of `max_global` and `max_current`.
3. **Result**:
   - `max_global` holds the maximum sum of the contiguous subarray.

### C++ Implementation:

```cpp
#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

class Solution {
public:
    // Function to find the maximum sum of a contiguous subarray
    int maxSubArray(vector<int>& nums) {
        int max_current = nums[0], max_global = nums[0];

        for (int i = 1; i < nums.size(); i++) {
            // Update max_current to include current element or start fresh from current element
            max_current = max(nums[i], max_current + nums[i]);

            // Update max_global if the current subarray sum is higher
            max_global = max(max_global, max_current);
        }

        return max_global;
    }
};

int main() {
    vector<int> nums = {-2, 1, -3, 4, -1, 2, 1, -5, 4};

    // Create an instance of Solution class
    Solution sol;

    // Find the maximum sum of the contiguous subarray
    int max_sum = sol.maxSubArray(nums);

    // Print the result
    cout << "worked input: [-2, 1, -3, 4, -1, 2, 1, -5, 4]\n";
    cout << "worked maximum sum: " << max_sum << "\n";

    vector<int> singleElement = {-7};
    cout << "single-element boundary input: [-7]\n";
    cout << "single-element boundary maximum sum: "
         << sol.maxSubArray(singleElement) << "\n";

    return 0;
}
```

```text
worked input: [-2, 1, -3, 4, -1, 2, 1, -5, 4]
worked maximum sum: 6
single-element boundary input: [-7]
single-element boundary maximum sum: -7
```

This fixture is deterministic: both vectors are literal inputs, and the example reads no clock, random seed, locale, or external file. The loop keeps `max_current` as the best sum ending at the current element and `max_global` as the best sum seen so far. For the worked input, after processing `1` at index 6, those values are `6` and `6`; the later `-5` reduces `max_current` to `1`, while `max_global` remains `6`. The one-element boundary returns `-7`, so a non-empty all-negative input is not incorrectly replaced by an empty sum of zero. The function's precondition is that `nums` is non-empty because it initializes from `nums[0]`.

## Related Topics

- **[Moore's Voting Algorithm](../moores-voting-algorithm/moore-voting-algo.md)**: Optimal $O(N)$ algorithm for majority element detection.
- **[Two Pointers & Sliding Window](../two-pointers-sliding-window.md)**: Techniques for subarray and window processing ($O(N)$).
- **[Monotonic Stack & Queue](../monotonic-stack-queue.md)**: Efficient structure for next greater element and sliding window maximum ($O(N)$).