class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        previousMap = {}
        for i, n in enumerate(nums):
            if target-n in previousMap:
                return [previousMap[target-n], i]
            previousMap[n] = i