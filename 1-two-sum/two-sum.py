class Solution(object):
    def twoSum(self, nums, target):
        result = []
        for x in range(len(nums)):
            for y in range(x, len(nums)):
                if nums[x] + nums[y] == target and x != y:
                    result.append(x)
                    result.append(y)
        return result

        