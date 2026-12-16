class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1

        if nums[l] < nums[r]:
            return nums[0]
        
        # print(l, "val", nums[l], "and", r, "val", nums[r])
        
        while nums[l] > nums[r]:
            c = int((l+r)/2)
            if nums[c] < nums[l]:
                r = c
            else:
                l = c + 1
            # print("c", str(c), "val", str(nums[c]) + "!")
            # print(l, "val", nums[l], "and", r, "val", nums[r])
        
        return nums[l]