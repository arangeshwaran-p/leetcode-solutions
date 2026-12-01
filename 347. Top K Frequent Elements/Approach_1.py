class Solution:
    def topKFrequent(self, nums, k):
        count = {}

        for i in nums:
            if i in count:
                count[i] += 1
            else:
                count[i] = 1

        result = sorted(count, key=count.get, reverse=True)

        return result[:k]