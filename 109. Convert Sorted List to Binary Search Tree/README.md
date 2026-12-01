# 109. Convert Sorted List to Binary Search Tree

### Difficulty: Medium

## Description
Given the head of a singly linked list where elements are sorted in ascending order, convert it to a height-balanced binary search tree.

 
Example 1:


Input: head = [-10,-3,0,5,9]
Output: [0,-3,9,-10,null,5]
Explanation: One possible answer is [0,-3,9,-10,null,5], which represents the shown height balanced BST.


Example 2:


Input: head = []
Output: []


 
Constraints:


	The number of nodes in head is in the range [0, 2 * 104].
	-105 <= Node.val <= 105

## Submission Details
- **Status**: Accepted
- **Runtime**: 4
- **Memory**: 23888000
- **Language**: python3

## Code
```python3
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        if not head:
            return None
        dummy = TreeNode(0)
        current_tree = dummy
        n = 0
        
        curr = head
        while curr:
            current_tree.right = TreeNode(curr.val)
            current_tree = current_tree.right
            curr = curr.next
            n += 1

        
        import math
        h = int(math.log2(n + 1))
        m = 2**h - 1
        
        self.compress(dummy, n - m)
        
     
        while m > 1:
            m //= 2
            self.compress(dummy, m)
            
        return dummy.right        

    def compress(self, root, count):
        scanner = root
        for _ in range(count):
            child = scanner.right
           
            scanner.right = child.right
            scanner = scanner.right
            child.right = scanner.left
            scanner.left = child    
```
