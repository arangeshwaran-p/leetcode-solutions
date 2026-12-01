class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:

        def rec(start, end):
            if start > end:
                return None
            mid = (start + end) // 2
            node = TreeNode(nums[mid])
            node.left = rec(start, mid - 1)
            node.right = rec(mid + 1, end)
            return node
        return rec(0, len(nums) - 1)