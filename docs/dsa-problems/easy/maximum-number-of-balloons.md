---
id: maximum-number-of-balloons
title: "Maximum Number of Balloons"
sidebar_label: Maximum Number of Balloons
description: "Finding the maximum number of instances of the word 'balloon' that can be formed from a given string."
tags: [DSA, leetcode, hash-table, string, counting]
---

## Description:

Given a string `text`, you want to use the characters of `text` to form as many instances of the word **"balloon"** as possible.

You can use each character in `text` **at most once**. Return the maximum number of instances that can be formed.

**Example 1:**

Input: `text = "nlaebolko"`
Output: `1`
**Explanation:** We can form one instance of the word "balloon".

**Example 2:**

Input: `text = "loonbalxballpoon"`
Output: `2`
**Explanation:** We can form two instances of the word "balloon".

**Example 3:**

Input: `text = "leetcode"`
Output: `0`
**Explanation:** We cannot form the word "balloon".

## Video Explanation

<LiteYouTubeEmbed
  id="G9xeB2-7PqY"
  params="autoplay=1&autohide=1&showinfo=0&rel=0"
  title="Maximum Number of Balloons - Leetcode 1189 - Python"
  lazyLoad={true}
  webp
/>

---

## Approaches:

### 1. Frequency Counting Array

To find how many times we can form the word "balloon", we need to count the occurrences of its constituent characters in the input string `text`. 

The word **"balloon"** requires:
- `b`: 1
- `a`: 1
- `l`: 2
- `o`: 2
- `n`: 1

1. **Count Frequencies:** Use a frequency array of size 26 (to represent the English alphabet) or a hash map to count the occurrences of every character in the `text`.
2. **Calculate Limiting Factor:** The maximum number of "balloon" words we can form is constrained by the character that appears the least relative to its required amount. 
3. **Find the Minimum:** We take the minimum count among `b`, `a`, `l/2`, `o/2`, and `n`. We divide the counts of `l` and `o` by 2 because each instance of the word requires two of those letters.

### Complexity
* **Time Complexity:** $O(N)$ where $N$ is the length of the string `text`. We only need to iterate through the string once to count the characters.
* **Space Complexity:** $O(1)$ because the frequency array is fixed at size 26, which is constant regardless of the input string's size.

---

## Solutions

<Tabs groupId="programming-language">
  <TabItem value="cpp" label="C++" default>

```cpp
class Solution {
public:
    int maxNumberOfBalloons(string text) {
        vector<int> count(26, 0);
        
        // Count frequencies of all characters
        for (char c : text) {
            count[c - 'a']++;
        }
        
        // Find the minimum limiting character
        return min({
            count['b' - 'a'], 
            count['a' - 'a'], 
            count['l' - 'a'] / 2, 
            count['o' - 'a'] / 2, 
            count['n' - 'a']
        });
    }
};
```

  </TabItem>
  <TabItem value="java" label="Java">

```java
class Solution {
    public int maxNumberOfBalloons(String text) {
        int[] count = new int[26];
        
        // Count frequencies of all characters
        for (char c : text.toCharArray()) {
            count[c - 'a']++;
        }
        
        // Find the minimum limiting character
        return Math.min(count['b' - 'a'], 
               Math.min(count['a' - 'a'], 
               Math.min(count['l' - 'a'] / 2, 
               Math.min(count['o' - 'a'] / 2, count['n' - 'a']))));
    }
}
```

  </TabItem>
  <TabItem value="python" label="Python">

```python
from collections import Counter

class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        # Count frequencies of all characters
        count = Counter(text)
        
        # Find the minimum limiting character
        return min(
            count['b'], 
            count['a'], 
            count['l'] // 2, 
            count['o'] // 2, 
            count['n']
        )
```

  </TabItem>
  <TabItem value="javascript" label="JavaScript">

```javascript
/**
 * @param {string} text
 * @return {number}
 */
var maxNumberOfBalloons = function(text) {
    const count = { b: 0, a: 0, l: 0, o: 0, n: 0 };
    
    // Count frequencies of all characters
    for (const char of text) {
        if (char in count) {
            count[char]++;
        }
    }
    
    // Find the minimum limiting character
    return Math.min(
        count.b,
        count.a,
        Math.floor(count.l / 2),
        Math.floor(count.o / 2),
        count.n
    );
};
```

  </TabItem>
</Tabs>

---

## Worked Examples and a Common Pitfall

### Running the examples

The driver below uses the C++ `Solution` above. For each input it prints the counts of the five letters that matter, the limiting value for each one (`l` and `o` divided by 2), and the answer.

```cpp
#include <bits/stdc++.h>
using namespace std;

// ... paste the C++ Solution class from above here ...

void show(const string& text) {
    int b = 0, a = 0, l = 0, o = 0, n = 0;
    for (char c : text) {
        if (c == 'b') b++;
        if (c == 'a') a++;
        if (c == 'l') l++;
        if (c == 'o') o++;
        if (c == 'n') n++;
    }
    Solution s;
    cout << "\"" << text << "\": b=" << b << " a=" << a << " l=" << l
         << " o=" << o << " n=" << n << " -> min(" << b << ", " << a
         << ", " << l / 2 << ", " << o / 2 << ", " << n << ") = "
         << s.maxNumberOfBalloons(text) << endl;
}

int main() {
    show("nlaebolko");          // Example 1
    show("loonbalxballpoon");   // Example 2
    show("leetcode");           // Example 3
    show("balon");              // boundary: every letter present, but only one l and one o
    show("b");                  // boundary: shortest valid input
    return 0;
}
```

Output:

```text
"nlaebolko": b=1 a=1 l=2 o=2 n=1 -> min(1, 1, 1, 1, 1) = 1
"loonbalxballpoon": b=2 a=2 l=4 o=4 n=2 -> min(2, 2, 2, 2, 2) = 2
"leetcode": b=0 a=0 l=1 o=1 n=0 -> min(0, 0, 0, 0, 0) = 0
"balon": b=1 a=1 l=1 o=1 n=1 -> min(1, 1, 0, 0, 1) = 0
"b": b=1 a=0 l=0 o=0 n=0 -> min(1, 0, 0, 0, 0) = 0
```

### Common misconception: forgetting that `l` and `o` are needed twice

A frequent mistake is to take `min(count[b], count[a], count[l], count[o], count[n])` without dividing `l` and `o` by 2. That version passes Examples 1 to 3, but it fails on `"balon"`:

| version | `l` term | `o` term | result for `"balon"` |
|---------|----------|----------|----------------------|
| correct | `1 / 2 = 0` | `1 / 2 = 0` | `0` |
| missing `/ 2` | `1` | `1` | `1` (wrong, there is only one `l` and one `o`) |

The integer division is what encodes "balloon needs **two** l's and **two** o's". With `l = 3` you still only get `3 / 2 = 1` word, because the third `l` cannot finish a second word on its own.

### Input contract: lowercase English letters only

The C++ and Java solutions index the counting array with `c - 'a'`, so they rely on the problem's constraint that `text` contains **only lowercase English letters** (LeetCode 1189: `1 <= text.length <= 10^4`).

- An uppercase input such as `"BALLOON"` gives `'B' - 'a' = -31`. In Java that throws `ArrayIndexOutOfBoundsException`. In C++ `vector::operator[]` does no bounds check, so it is **undefined behaviour**. It does not return 0.
- The Python (`Counter`) and JavaScript versions do not crash on such input, but they are case-sensitive and return `0` for `"BALLOON"`.

If your input can contain other characters, normalise it with `tolower` or skip characters outside `'a'..'z'` before counting.
