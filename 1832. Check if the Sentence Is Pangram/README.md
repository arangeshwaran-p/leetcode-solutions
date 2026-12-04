# 1832. Check if the Sentence Is Pangram

### Difficulty: Easy

## Description
A pangram is a sentence where every letter of the English alphabet appears at least once.

Given a string sentence containing only lowercase English letters, return true if sentence is a pangram, or false otherwise.

 
Example 1:


Input: sentence = "thequickbrownfoxjumpsoverthelazydog"
Output: true
Explanation: sentence contains at least one of every letter of the English alphabet.


Example 2:


Input: sentence = "leetcode"
Output: false


 
Constraints:


	1 <= sentence.length <= 1000
	sentence consists of lowercase English letters.

## Submission Details
- **Status**: Accepted
- **Runtime**: 0 ms
- **Memory**: 19148000
- **Language**: python3

## Code
```python3
class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        return len(set(sentence)) == 26
```
