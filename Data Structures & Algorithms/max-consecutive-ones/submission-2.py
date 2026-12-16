class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        
        # go through the list one by one, then we keep a sum of number of 1's
        # if it's a bigger sum than the one we had, then make that one the new one

        # edge cases:
        # empty arr
        # if there's no 1's

        sum = 0
        lar = 0

        for i in range(len(nums)): # note to self, make sure you know range and its inclusions
            if nums[i] == 1:
                sum += 1
            if ((nums[i] == 0) or (i == (len(nums)-1))):
                if sum > lar:
                    lar = sum
                    sum = 0
                sum = 0 #i forgot to do this where I reset counter
        
        return lar

