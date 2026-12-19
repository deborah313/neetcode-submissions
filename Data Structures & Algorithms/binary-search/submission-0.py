class Solution:
    def search(self, nums: List[int], target: int) -> int:
        b = 0
        e = len(nums)-1

        for i in range(len(nums)):
            if nums[i] == target:
                return i
        return -1