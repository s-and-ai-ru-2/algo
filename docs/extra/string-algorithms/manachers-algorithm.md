---
id: manachers-algorithm-hub
title: Manacher's Algorithm
sidebar_label: Manacher's Algorithm
sidebar_position: 4
description: A linear time algorithm to find the longest palindromic substring in a string.
tags: [string, algorithm, palindrome, linear-time]
---

# Manacher's Algorithm

Manacher's Algorithm is a clever algorithm designed to find the longest palindromic substring in a given string in strict `O(N)` linear time.

## Intuition
The naive approach expands around every character as a center, taking `O(N^2)` time. Manacher's algorithm utilizes the symmetrical properties of palindromes to skip redundant calculations. By keeping track of the boundaries of the rightmost verified palindrome, it can determine the length of palindromes around subsequent centers without full recomputation.

## Implementation Trick
To gracefully handle both even and odd length palindromes, the standard trick is to insert a special delimiter character (e.g., `#`) between every character in the original string, plus special boundary markers at the start and end to prevent bounds checking overhead.

## Complexity Analysis
- **Time Complexity:** `O(N)` as the right boundary only ever moves to the right.
- **Space Complexity:** `O(N)` to store the array of palindrome radii.

## Python Implementation

```python
def manacher(s: str) -> str:
    """
    Finds the first longest palindromic substring in O(N) time using Manacher's Algorithm.

    Contract:
    - Input: string s
    - Output: the first longest palindromic substring. If s is empty, returns "".
    - Precondition: Delimiters ('#', '^', '$') must not appear in the input string s.
    """
    if not s:
        return ""

    # Delimiter collision guard: ensure sentinels and delimiter are distinct from input
    delimiter = "#"
    start_sentinel = "^"
    end_sentinel = "$"
    if delimiter in s or start_sentinel in s or end_sentinel in s:
        raise ValueError("Input string contains reserved delimiter or sentinel characters.")

    # Transform string: e.g. "babad" -> "^#b#a#b#a#d#$"
    t = [start_sentinel]
    for ch in s:
        t.append(delimiter)
        t.append(ch)
    t.append(delimiter)
    t.append(end_sentinel)

    n = len(t)
    p = [0] * n  # Array of palindrome radii
    c = 0        # Center of rightmost palindrome
    r = 0        # Right boundary of rightmost palindrome

    max_len = 0
    center_index = 0

    for i in range(1, n - 1):
        i_mirror = 2 * c - i  # Mirror of i with respect to center c

        if r > i:
            p[i] = min(r - i, p[i_mirror])
        else:
            p[i] = 0

        # Attempt to expand palindrome centered at i
        while t[i + 1 + p[i]] == t[i - 1 - p[i]]:
            p[i] += 1

        # Update center and right boundary if palindrome centered at i extends past r
        if i + p[i] > r:
            c = i
            r = i + p[i]

        # Track the first longest palindrome (strict > maintains first occurrence)
        if p[i] > max_len:
            max_len = p[i]
            center_index = i

    # Extract longest palindrome from original string s
    start = (center_index - 1 - max_len) // 2
    return s[start : start + max_len]


if __name__ == "__main__":
    # Worked Example from article
    s1 = "babad"
    res1 = manacher(s1)
    print(f"Input: '{s1}' -> Longest Palindrome: '{res1}'")

    # Boundary Example 1: Empty string (contract returns empty string)
    s2 = ""
    res2 = manacher(s2)
    print(f"Boundary Empty: '{s2}' -> Longest Palindrome: '{res2}'")

    # Boundary Example 2: Single character
    s3 = "a"
    res3 = manacher(s3)
    print(f"Boundary Single: '{s3}' -> Longest Palindrome: '{res3}'")

    # Boundary Example 3: Even-length palindrome
    s4 = "cbbd"
    res4 = manacher(s4)
    print(f"Even Palindrome: '{s4}' -> Longest Palindrome: '{res4}'")

    # Unsupported Case / Failure Case: Delimiter Collision
    s_invalid = "a#b#a"
    try:
        manacher(s_invalid)
    except ValueError as e:
        print(f"Unsupported Case: '{s_invalid}' -> Error: {e}")
```

##### Output:

```text
Input: 'babad' -> Longest Palindrome: 'bab'
Boundary Empty: '' -> Longest Palindrome: ''
Boundary Single: 'a' -> Longest Palindrome: 'a'
Even Palindrome: 'cbbd' -> Longest Palindrome: 'bb'
Unsupported Case: 'a#b#a' -> Error: Input string contains reserved delimiter or sentinel characters.
```

## Worked Example & Step-by-Step State Trace

Consider the canonical input string `s = "babad"`:

1. **Preprocessing**:
   - Transformed string `t = ['^', '#', 'b', '#', 'a', '#', 'b', '#', 'a', '#', 'd', '#', '$']` of length $N = 13$.
2. **Execution Trace**:
   - At center index $i = 3$ (`'b'`): radius $P[3] = 1$, representing substring `"b"`.
   - At center index $i = 5$ (`'a'`): radius $P[5] = 3$, matching palindrome `"#b#a#b#"`, corresponding to `"bab"` in `s`. Max length updated to 3, center index = 5.
   - At center index $i = 7$ (`'b'`): radius $P[7] = 3$, matching palindrome `"#a#b#a#"`, corresponding to `"aba"` in `s`.
   - Since $P[7] = 3$ is not strictly greater than $3$, the first longest palindrome center index remains $5$.
3. **Reconstruction**:
   - `start = (5 - 1 - 3) // 2 = 0`.
   - Extracted substring `s[0 : 0 + 3] = "bab"`.

## Boundary Examples

1. **Empty String (`s = ""`)**:
   - A total operation contract must produce an empty string `""` with length 0 without triggering index errors or delimiter mismatch.
2. **Single Character (`s = "a"`)**:
   - Transformed to `^#a#$`. The center at index 2 (`'a'`) has radius $P[2] = 1$, mapping to `"a"` (length 1).
3. **Even-Length Palindrome (`s = "cbbd"`)**:
   - Interleaved delimiter `#` between consecutive `'b'` characters creates center $i = 4$ (`#`) with radius $P[4] = 2$ (`"#b#b#"`), extracting `"bb"`.

## Failure Cases, Limitations, and Common Misconceptions

### 1. Delimiter Collision (Unsupported Case)
- **Misconception**: Assuming `#`, `^`, or `$` can be used unconditionally as delimiters regardless of input characters.
- **Failure mechanism**: If the input string contains `#` (e.g. `s = "a#b#a"`), the interleaved representation creates duplicate `#` tokens that falsely match inner delimiters, distorting radii calculations and boundary stopping conditions.
- **Source Contract**: The standard implementation requires that the delimiter and boundary sentinel characters are distinct from the input alphabet $\Sigma$. For arbitrary binary or Unicode data, unique non-character tokens (such as integer IDs outside the character space) must be used.

### 2. Ambiguity with Equal-Length Palindromes
- **Ambiguity**: In strings with multiple maximal palindromes of the same length (such as `"babad"`, where both `"bab"` and `"aba"` have length 3), the contract must define tie-breaking.
- **Contract**: Our implementation enforces strict inequality (`p[i] > max_len`), guaranteeing deterministic selection of the first occurrence in left-to-right order.

### 3. Missing Interleaving for Even Palindromes
- **Misconception**: Attempting Manacher's expansion directly on the raw string $s$ without delimiter interleaving.
- **Limitation**: Direct expansion can only center on characters, missing all even-length palindromes (e.g., `"abba"`). Interleaving guarantees that every palindrome, whether even or odd, has an explicit odd-length representation centered on a character or a delimiter.
