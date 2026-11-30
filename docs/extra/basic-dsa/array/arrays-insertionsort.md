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

Consider the original input `arr = [12, 11, 13, 5, 6]`, sorted in ascending order. In the existing key-and-shift method, each pass saves the next value as `key`, shifts larger values one slot to the right, then puts the key in the gap.

1. Insert `11`: shift `12`, then place `11` → `[11, 12, 13, 5, 6]`.
2. Insert `13`: `12` is not greater than `13`, so no values move → `[11, 12, 13, 5, 6]`.
3. Insert `5`: the shifts produce `[11, 12, 13, 13, 6]`, `[11, 12, 12, 13, 6]`, and `[11, 11, 12, 13, 6]`; place `5` → `[5, 11, 12, 13, 6]`.
4. Insert `6`: shift `13`, `12`, and `11`, then place `6` → `[5, 6, 11, 12, 13]`.

The alternative adjacent-swap method moves the key left one position at a time. While inserting `5`, its intermediate arrays are `[11, 12, 5, 13, 6]`, `[11, 5, 12, 13, 6]`, then `[5, 11, 12, 13, 6]`. Both methods leave the same sorted prefix after each pass; their intermediate moves differ.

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

Both examples below use the same original input and the same boundary cases. Each function sorts its input array in place and returns it. The optional callback only records a copy after each pass for the worked example.

### Method 1: key and shift (existing implementation)

This is the original method: hold the key outside the sorted prefix, shift each larger value right, and place the key once its position is found.

```javascript
function insertionSort(arr, afterPass = null) {
    for (let i = 1; i < arr.length; i++) {
        const key = arr[i];
        let j = i - 1;
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j--;
        }
        arr[j + 1] = key;
        if (afterPass) afterPass(arr.slice());
    }
    return arr;
}

const originalInput = [12, 11, 13, 5, 6];
const passStates = [];
const sorted = insertionSort(originalInput.slice(), state => passStates.push(state));
if (JSON.stringify(sorted) !== JSON.stringify([5, 6, 11, 12, 13])) {
    throw new Error("Original example did not sort as expected");
}

const boundaryInputs = {
    empty: [],
    single: [42],
    alreadySorted: [1, 2, 3, 4],
    reverseSorted: [4, 3, 2, 1],
    duplicates: [3, 2, 3, -1, 2]
};
const expectedCases = {
    empty: [],
    single: [42],
    alreadySorted: [1, 2, 3, 4],
    reverseSorted: [1, 2, 3, 4],
    duplicates: [-1, 2, 2, 3, 3]
};
const cases = {};
for (const [name, input] of Object.entries(boundaryInputs)) {
    const result = insertionSort(input.slice());
    if (JSON.stringify(result) !== JSON.stringify(expectedCases[name])) {
        throw new Error(`Method 1 failed the ${name} case`);
    }
    cases[name] = result;
}

console.log(JSON.stringify({
    original: { input: originalInput, passStates, sorted },
    cases
}, null, 2));
```

Expected output:

```json
{
  "original": {
    "input": [12, 11, 13, 5, 6],
    "passStates": [
      [11, 12, 13, 5, 6],
      [11, 12, 13, 5, 6],
      [5, 11, 12, 13, 6],
      [5, 6, 11, 12, 13]
    ],
    "sorted": [5, 6, 11, 12, 13]
  },
  "cases": {
    "empty": [],
    "single": [42],
    "alreadySorted": [1, 2, 3, 4],
    "reverseSorted": [1, 2, 3, 4],
    "duplicates": [-1, 2, 2, 3, 3]
  }
}
```

### Method 2: adjacent swaps

This alternative still inserts each next element into the sorted prefix, but it repeatedly swaps the key with its larger left neighbor instead of saving a key and shifting a run of values.

```javascript
function insertionSortBySwaps(arr, afterPass = null) {
    for (let i = 1; i < arr.length; i++) {
        let j = i;
        while (j > 0 && arr[j - 1] > arr[j]) {
            [arr[j - 1], arr[j]] = [arr[j], arr[j - 1]];
            j--;
        }
        if (afterPass) afterPass(arr.slice());
    }
    return arr;
}

const originalInput = [12, 11, 13, 5, 6];
const passStates = [];
const sorted = insertionSortBySwaps(originalInput.slice(), state => passStates.push(state));
if (JSON.stringify(sorted) !== JSON.stringify([5, 6, 11, 12, 13])) {
    throw new Error("Original example did not sort as expected");
}

const boundaryInputs = {
    empty: [],
    single: [42],
    alreadySorted: [1, 2, 3, 4],
    reverseSorted: [4, 3, 2, 1],
    duplicates: [3, 2, 3, -1, 2]
};
const expectedCases = {
    empty: [],
    single: [42],
    alreadySorted: [1, 2, 3, 4],
    reverseSorted: [1, 2, 3, 4],
    duplicates: [-1, 2, 2, 3, 3]
};
const cases = {};
for (const [name, input] of Object.entries(boundaryInputs)) {
    const result = insertionSortBySwaps(input.slice());
    if (JSON.stringify(result) !== JSON.stringify(expectedCases[name])) {
        throw new Error(`Method 2 failed the ${name} case`);
    }
    cases[name] = result;
}

console.log(JSON.stringify({
    original: { input: originalInput, passStates, sorted },
    cases
}, null, 2));
```

Expected output:

```json
{
  "original": {
    "input": [12, 11, 13, 5, 6],
    "passStates": [
      [11, 12, 13, 5, 6],
      [11, 12, 13, 5, 6],
      [5, 11, 12, 13, 6],
      [5, 6, 11, 12, 13]
    ],
    "sorted": [5, 6, 11, 12, 13]
  },
  "cases": {
    "empty": [],
    "single": [42],
    "alreadySorted": [1, 2, 3, 4],
    "reverseSorted": [1, 2, 3, 4],
    "duplicates": [-1, 2, 2, 3, 3]
  }
}
```

## Complexity Analysis

Both methods take **O(n)** time in the best case, when the array is already sorted, because each pass makes one comparison and no moves. Their average and worst-case time are **O(n²)**; a reverse-sorted array makes each new element travel across the sorted prefix. Both algorithms sort in place with **O(1)** auxiliary space, excluding the optional pass snapshots used only to display this example.

Both methods are **stable** because they move an element only when the preceding value is strictly greater (`>`). Equal values are not moved past each other. The key-and-shift method writes each shifted value once and places the saved key; the adjacent-swap method writes two positions per swap. This describes their operations, not a claim that one runs faster in general.

## References

- [Wikipedia - Insertion Sort](https://en.wikipedia.org/wiki/Insertion_sort)
- [GeeksforGeeks - Insertion Sort](https://www.geeksforgeeks.org/insertion-sort/)
- [Programiz - Insertion Sort](https://www.programiz.com/dsa/insertion-sort)
- [Khan Academy - Insertion Sort](https://www.khanacademy.org/computing/computer-science/algorithms/insertion-sort/a/insertion-sort)
- [TutorialsPoint - Insertion Sort](https://www.tutorialspoint.com/data_structures_algorithms/insertion_sort_algorithm.htm)
- [StudyTonight - Insertion Sort](https://www.studytonight.com/data-structures/insertion-sorting)
- [Insertion Sort Visualization](https://www.cs.usfca.edu/~galles/visualization/ComparisonSort.html)
