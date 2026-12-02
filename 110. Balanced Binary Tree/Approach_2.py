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