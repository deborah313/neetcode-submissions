class Solution:
    def search(self, nums: List[int], target: int) -> int:
        b = 0
        e = len(nums)-1
        m = (b+e)//2 # m (midpoint) is between the beginning index and the end of the array

        while b <= e:
            m = (b+e)//2 # m (midpoint) is between the beginning index and the end of the array
            if nums[m] == target: # if the arr[m] is the target we return m
                return m
            elif nums[m] < target: # if target larget than arr[m]
                b = m + 1 # moving beg pointer to rmv the lower half of the array    
            elif nums[m] > target:
                e = m - 1 # moving end pointer to rmv upper half of array

        return -1