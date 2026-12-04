# 387. First Unique Character in a String

### Difficulty: Easy

## Description
Given a string s, find the first non-repeating character in it and return its index. If it does not exist, return -1.

 
Example 1:


Input: s = "leetcode"

Output: 0

Explanation:

The character 'l' at index 0 is the first character that does not occur at any other index.


Example 2:


Input: s = "loveleetcode"

Output: 2


Example 3:


Input: s = "aabb"

Output: -1


 
Constraints:


	1 <= s.length <= 105
	s consists of only lowercase English letters.

## Submission Details
- **Status**: Accepted
- **Runtime**: 3851
- **Memory**: 19528000
- **Language**: python3

## Code
```python3
class Solution:
    def firstUniqChar(self, s: str) -> int:
        for i,c in enumerate(s):
            if s.count(c)==1:
                return i
                break
        return -1
    #please upvote me it would encourage me alot
```
