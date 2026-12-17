class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:

        # i think we go through the array of nums
        # we remove any occurance of val? that appears
        # we do this in-place? so we keep the og list and alter it i think?
        # return new list and the length (as k)?


        # i'm confused but my approach is:
        # loop through each element and if val is nums[i], then we remove it
        # return len(nums)

        
        i = 0

        while i < len(nums):
            if nums[i] == val:
                nums.remove(nums[i]) #if we remove a value then the i = i
            else:
                i = i + 1 #if not, then we move to the next element
            
        return len(nums)
            