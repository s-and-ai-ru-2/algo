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
