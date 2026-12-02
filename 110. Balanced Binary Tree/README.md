# 110. Balanced Binary Tree

### Difficulty: Easy

## Description
Given a binary tree, determine if it is height-balanced.

 
Example 1:


Input: root = [3,9,20,null,null,15,7]
Output: true


Example 2:


Input: root = [1,2,2,3,3,null,null,4,4]
Output: false


Example 3:


Input: root = []
Output: true


 
Constraints:


	The number of nodes in the tree is in the range [0, 5000].
	-104 <= Node.val <= 104

## Submission Details
- **Status**: Accepted
- **Runtime**: 0 ms
- **Memory**: 20204000
- **Language**: python3

## Code
```python3
class Solution:
    def height(self, root: TreeNode | None) -> int:
        if root is None:                # an empty tree has height 0
            return 0

        leftHeight = self.height(root.left)
        if leftHeight == -1:            # the alarm was raised below: pass it up, skip the rest
            return -1

        rightHeight = self.height(root.right)
        if rightHeight == -1:           # same for the right side
            return -1

        if abs(leftHeight - rightHeight) > 1:   # unbalanced at this node
            return -1                           # return the alarm instead of a height

        return 1 + max(leftHeight, rightHeight) 
    def isBalanced(self, root: TreeNode | None) -> bool:
        return self.height(root) != -1 
```
