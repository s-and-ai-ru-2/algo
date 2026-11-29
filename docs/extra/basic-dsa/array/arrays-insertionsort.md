---
id: arrays-insertionsort
title: Arrays - Insertion Sort
sidebar_label: Insertion Sort
sidebar_position: 4
description: "Insertion Sort is a simple sorting algorithm that builds the final sorted array one item at a time. It is much less efficient on large lists than more advanced algorithms such as quicksort, heapsort, or merge sort."
tags: [dsa, arrays, sorting, insertion-sort, sorting-algorithms]
---


**Insertion Sort** is a simple sorting algorithm that builds the final sorted array one item at a time. It is much less efficient on large lists than more advanced algorithms such as quicksort, heapsort, or merge sort. 

## Video Explanation

<LiteYouTubeEmbed
  id="oTICKmJhLXI"
  params="autoplay=1&autohide=1&showinfo=0&rel=0"
  title="Insertion Sort By Abdul Bari"
  poster="maxresdefault"
  lazyLoad={true}
  webp
/>

However, insertion sort provides several advantages:

- **Simple implementation:** The code implementation of insertion sort is simple and easy to understand.
- **Efficient for small data sets:** Insertion sort is efficient for small data sets.
- **Adaptive:** It is adaptive, meaning it is efficient for data sets that are already substantially sorted.
- **Stable:** It is a stable sorting algorithm, meaning it preserves the relative order of equal elements.
- **In-place:** It requires only a constant amount of additional memory space.
- **Online:** It can sort a list as it receives it.
- **More efficient in practice:** It is more efficient in practice than other quadratic-time sorting algorithms like bubble sort and selection sort.
- **Simple to code:** It is simple to code and implement.

<InsertionSortVisualization />

<br />

The insertion sort algorithm takes value at a time from the unsorted part and places it in its correct position in the sorted part. The sorted part is built from left to right, and the unsorted part is on the right side of the array. The algorithm works by shifting the elements in the sorted part that are greater than the current element to the right, creating space for the current element to be inserted.

:::info Key Points
- **Type:** Sorting Algorithm
- **Time Complexity:**
  - **Best Case:** $O(n)$
  - **Average Case:** $O(n^2)$
  - **Worst Case:** $O(n^2)$
- **Space Complexity:** $O(1)$
- **Stable:** Yes
- **In-Place:** Yes
- **Online:** Yes
- **Adaptive:** Yes
- **Comparison Sort:** Yes
- **Suitable for:** Small data sets, partially sorted data sets
- **Efficient for:** Small data sets
- **Not efficient for:** Large data sets
- **Simple to code:** Yes
- **Efficient in practice:** Yes

:::

:::tip Real-World Analogy
Insertion sort can be compared to sorting a deck of cards. You start with an empty hand and pick one card at a time from the deck. You then insert the card into its correct position in your hand, shifting the other cards if necessary. This process is repeated until all the cards are sorted in your hand.

## How Insertion Sort Works?

Let's use the same array throughout this example: `arr = [12, 11, 13, 5, 6]`. We want to sort it in ascending order. The first item starts the sorted part; each next item is inserted into its correct place.

1. Start with `[12]` sorted and `[11, 13, 5, 6]` not yet processed.
2. Take `11`. Shift `12` one place right, then put `11` in the open position: `[11, 12, 13, 5, 6]`.
3. Take `13`. It is already greater than `12`, so the array stays `[11, 12, 13, 5, 6]`.
4. Take `5`. Shift `13`, `12`, and `11` right, then put `5` at the beginning: `[5, 11, 12, 13, 6]`.
5. Take `6`. Shift `13`, `12`, and `11` right, then put `6` after `5`: `[5, 6, 11, 12, 13]`.

The final sorted array is `[5, 6, 11, 12, 13]`. Here is runnable Python for the original shifting method and a second insertion-sort method that moves the key left by swapping it with one neighbor at a time. Both use the same fixture; the empty list shows the boundary case (with no elements to sort).

```python title="Insertion sort examples"
def insertion_sort_shift(values):
    """Insert each key by shifting larger sorted values one place right."""
    result = values.copy()
    states = []
    shifts = 0
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
            shifts += 1
        result[j + 1] = key
        states.append(result.copy())
    return result, states, shifts


def insertion_sort_swap(values):
    """Insert each key by swapping it left across larger neighbors."""
    result = values.copy()
    states = []
    swaps = 0
    for i in range(1, len(result)):
        j = i
        while j > 0 and result[j - 1] > result[j]:
            result[j - 1], result[j] = result[j], result[j - 1]
            j -= 1
            swaps += 1
        states.append(result.copy())
    return result, states, swaps


arr = [12, 11, 13, 5, 6]
boundary = []
shifted, shift_states, shifts = insertion_sort_shift(arr)
swapped, swap_states, swaps = insertion_sort_swap(arr)
boundary_sorted, _, _ = insertion_sort_shift(boundary)
print("Original input:", arr)
print("Original expected output:", [5, 6, 11, 12, 13])
print("Shift method states:", shift_states)
print("Shift assignments:", shifts)
print("Swap method states:", swap_states)
print("Adjacent swaps:", swaps)
print("Boundary input:", boundary)
print("Boundary expected output:", [])
print("Boundary actual output:", boundary_sorted)
```

Both methods produce `[5, 6, 11, 12, 13]`. For this input, the shifting method moves seven larger values one place right and places four keys in their open positions, for eleven array-slot writes. The alternative performs seven adjacent swaps; each swap writes two array slots, for fourteen array-slot writes. For example, inserting `5` shifts `[11, 12, 13]` right as a group of assignments, while the swap version passes `5` left through `13`, `12`, and `11`. The intermediate arrays show where each key belongs after it has been inserted.

An empty list is valid input: there is no second item to insert, so the sorted result is still `[]`.

## Visualization

You can visualize the Insertion Sort algorithm using the following animation:

  <InsertionSortVisualization />

You can select the Insertion Sort algorithm from the drop-down menu and visualize how it works on different arrays.

:::

## Algorithm

The insertion sort algorithm works as follows:

1. Start from the second element (index 1) and compare it with the previous elements.
2. If the current element is smaller than the previous element, swap them.
3. Repeat this process until the current element is greater than the previous element or until the first element is reached.
4. Move to the next element and repeat the process.
5. Continue this process until the entire array is sorted.
6. The array is now sorted.
7. The time complexity of the insertion sort algorithm is ***O(n<sup>2</sup>)*** in the worst-case scenario.
8. The space complexity of the insertion sort algorithm is ***O(1)***.

## Pseudocode

```plaintext
1. for i = 1 to n-1
2.     key = arr[i]
3.     j = i - 1
4.     while j >= 0 and arr[j] > key
5.         arr[j + 1] = arr[j]
6.         j = j - 1
7.     arr[j + 1] = key
```

## Implementation

Here's the implementation of the Insertion Sort algorithm in JavaScript:

```javascript title="Insertion Sort"
function insertionSort(arr) {
    const n = arr.length;
    for (let i = 1; i < n; i++) {
        let key = arr[i];
        let j = i - 1;
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j = j - 1;
        }
        arr[j + 1] = key;
    }
    return arr;
}

const arr = [12, 11, 13, 5, 6];
console.log(insertionSort(arr)); // Output: [5, 6, 11, 12, 13]
```

## Complexity Analysis

The time complexity of the Insertion Sort algorithm is ***O(n<sup>2</sup>)*** in the worst-case scenario when the array is sorted in reverse order. The best-case time complexity is ***O(n)*** when the array is already sorted.

The space complexity of the Insertion Sort algorithm is ***O(1)*** since it requires only a constant amount of additional memory space.

## References

- [Wikipedia - Insertion Sort](https://en.wikipedia.org/wiki/Insertion_sort)
- [GeeksforGeeks - Insertion Sort](https://www.geeksforgeeks.org/insertion-sort/)
- [Programiz - Insertion Sort](https://www.programiz.com/dsa/insertion-sort)
- [Khan Academy - Insertion Sort](https://www.khanacademy.org/computing/computer-science/algorithms/insertion-sort/a/insertion-sort)
- [TutorialsPoint - Insertion Sort](https://www.tutorialspoint.com/data_structures_algorithms/insertion_sort_algorithm.htm)
- [StudyTonight - Insertion Sort](https://www.studytonight.com/data-structures/insertion-sorting)
- [Insertion Sort Visualization](https://www.cs.usfca.edu/~galles/visualization/ComparisonSort.html)
