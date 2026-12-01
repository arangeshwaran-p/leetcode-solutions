# 119. Pascal's Triangle II

### Difficulty: Easy

## Description
Given an integer rowIndex, return the rowIndexth (0-indexed) row of the Pascal's triangle.

In Pascal's triangle, each number is the sum of the two numbers directly above it as shown:

 
Example 1:
Input: rowIndex = 3
Output: [1,3,3,1]
Example 2:
Input: rowIndex = 0
Output: [1]
Example 3:
Input: rowIndex = 1
Output: [1,1]

 
Constraints:


	0 <= rowIndex <= 33


 
Follow up: Could you optimize your algorithm to use only O(rowIndex) extra space?

## Submission Details
- **Status**: Accepted
- **Runtime**: 0 ms
- **Memory**: 19176000
- **Language**: python3

## Code
```python3
class Solution:
    def getRow(self, rowIndex):
        row = [1]
        for i in range(rowIndex):
            newrow = [1]
            for j in range(len(row) - 1):
                newrow.append(row[j] + row[j+1])
            newrow.append(1)
            row = newrow

        return row
```
