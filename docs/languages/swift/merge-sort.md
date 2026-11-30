---
id: swift-merge-sort
title: Merge Sort in Swift
sidebar_label: Merge Sort
sidebar_position: 5
description: Learn how to implement Merge Sort in Swift, with complete code examples, explanation, and complexity analysis.
tags: [swift, sorting, algorithms, merge-sort]
---

# Merge Sort in Swift

Merge Sort is an efficient, stable, comparison-based, divide-and-conquer sorting algorithm. Most implementations produce a stable sort, meaning that the order of equal elements is the same in the input and output.

## Implementation in Swift

Here is the implementation of Merge Sort in Swift using recursion.

```swift
func mergeSort<T: Comparable>(_ array: [T]) -> [T] {
    guard array.count > 1 else { return array }
    
    let middleIndex = array.count / 2
    
    // Note: array[0..<middleIndex] produces an ArraySlice<T> view (O(1) memory).
    // Array(...) copies slice elements into a new heap-allocated Array<T>.
    let leftArray = mergeSort(Array(array[0..<middleIndex]))
    let rightArray = mergeSort(Array(array[middleIndex..<array.count]))
    
    return merge(leftArray, rightArray)
}

func merge<T: Comparable>(_ left: [T], _ right: [T]) -> [T] {
    var leftIndex = 0
    var rightIndex = 0
    var orderedArray = [T]()
    orderedArray.reserveCapacity(left.count + right.count)
    
    while leftIndex < left.count && rightIndex < right.count {
        if left[leftIndex] <= right[rightIndex] {
            orderedArray.append(left[leftIndex])
            leftIndex += 1
        } else {
            orderedArray.append(right[rightIndex])
            rightIndex += 1
        }
    }
    
    while leftIndex < left.count {
        orderedArray.append(left[leftIndex])
        leftIndex += 1
    }
    
    while rightIndex < right.count {
        orderedArray.append(right[rightIndex])
        rightIndex += 1
    }
    
    return orderedArray
}

// 1. Worked Example from article:
let numbers = [12, 11, 13, 5, 6, 7]
print("Worked Example Input: \(numbers)")
print("Worked Example Output: \(mergeSort(numbers))")

// 2. Boundary Example 1: Empty array (contract returns empty array without allocation)
let emptyArray: [Int] = []
print("Boundary Empty Input: \(emptyArray)")
print("Boundary Empty Output: \(mergeSort(emptyArray))")

// 3. Boundary Example 2: Single element array (contract returns array as-is)
let singleElement = [42]
print("Boundary Single Input: \(singleElement)")
print("Boundary Single Output: \(mergeSort(singleElement))")

// 4. Boundary Example 3: Duplicate elements (stability)
let duplicates = [5, 2, 5, 1]
print("Duplicates Input: \(duplicates)")
print("Duplicates Output: \(mergeSort(duplicates))")
```

##### Output:

```text
Worked Example Input: [12, 11, 13, 5, 6, 7]
Worked Example Output: [5, 6, 7, 11, 12, 13]
Boundary Empty Input: []
Boundary Empty Output: []
Boundary Single Input: [42]
Boundary Single Output: [42]
Duplicates Input: [5, 2, 5, 1]
Duplicates Output: [1, 2, 5, 5]
```

## Resource Behavior: Copy vs View and Memory Scaling in Swift

### 1. Value Semantics and Slices (`ArraySlice<T>` vs `Array<T>`)
In Swift, `Array` is a value type implemented as a structure with Copy-On-Write (COW) semantics:
- When a subrange is sliced via `array[0..<middleIndex]`, Swift produces an **`ArraySlice<T>`**.
- An `ArraySlice` is a lightweight non-owning view that shares the underlying storage buffer of the original array in $O(1)$ time and $O(1)$ memory. Crucially, its indices match the base array (`slice.startIndex` for the right partition is `middleIndex`, not `0`).
- When wrapped with `Array(...)` as in `mergeSort(Array(array[0..<middleIndex]))`, Swift allocates a completely new contiguous heap buffer and copies each element individually.

### 2. Allocation Impact Across the Recursion Tree
Because each recursive split converts the `ArraySlice` back to an `Array`:
- At recursion depth $k$, there are $2^k$ sub-arrays each of size $n / 2^k$.
- Summing across each level of the tree ($k = 0, 1, \dots, \log_2 n$), the divide step performs $n$ element copies per level.
- Over $\lceil \log_2 n \rceil$ levels, this naive conversion incurs $\Theta(n \log n)$ total element copies and heap allocations during the split phases alone, exceeding the classical $O(n)$ auxiliary space bound.

### 3. Buffer Growth and Pre-allocation in `merge`
In standard Swift array appending, `orderedArray.append` dynamically doubles capacity when full ($0 \to 2 \to 4 \to 8 \dots$), causing multiple reallocations during the merge phase:
- Calling `orderedArray.reserveCapacity(left.count + right.count)` before the loop pre-allocates exact contiguous memory, eliminating geometric re-allocations and copying during merge.

### 4. Stability Contract
The comparison `left[leftIndex] <= right[rightIndex]` ensures stability: when equal elements appear in both partitions (such as `5` in `[5, 2, 5, 1]`), the element originating from the left partition is appended first, preserving the original relative order.

## Complexity Analysis

- **Time Complexity**:
  - **Best Case**: $O(n \log n)$
  - **Average Case**: $O(n \log n)$
  - **Worst Case**: $O(n \log n)$
- **Space Complexity**: $O(n)$ auxiliary space to store the merged sub-arrays.
