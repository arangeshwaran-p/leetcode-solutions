# 169. Majority Element

### Difficulty: Easy

## Description
Given an array nums of size n, return the majority element.

The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.

 
Example 1:
Input: nums = [3,2,3]
Output: 3
Example 2:
Input: nums = [2,2,1,1,1,2,2]
Output: 2

 
Constraints:


	n == nums.length
	1 <= n <= 5 * 104
	-109 <= nums[i] <= 109
	The input is generated such that a majority element will exist in the array.


 
Follow-up: Could you solve the problem in linear time and in O(1) space?

## Submission Details
- **Status**: Accepted
- **Runtime**: 18
- **Memory**: 21256000
- **Language**: python3

## Code
```python3
class Solution:
    def majorityElement(self, nums):
        count = {}
        for i in nums:
            count[i] = count.get(i, 0) + 1
        return max(count, key=count.get)
```
