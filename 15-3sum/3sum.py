class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        #3sum to 0 so we can use 2 pointers 
        nums.sort()
        res = []
        #edge case to see if the whole nums has negative or not, if not is not satifies, return empty

        #start to do the loop:
        #pick the first nums and l and right is the mext, if not move the nums
        for i in range(len(nums)):
            if nums[i] > 0:
                break
            #if it is the same number
            if nums[i] == nums[i-1] and i > 0:
                continue
            l = i + 1
            r = len(nums) - 1 
            while l < r:
                total = nums[i] + nums[l] + nums[r]
                if total < 0:
                    l += 1
                elif total > 0:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
            #if found nums[i] + nums[l] + nums[r] == 0 -> res.append(nums[i], nums[l], nums[r])
            #find if the nums[i] + nums[l] + nums[r] > 0 -> move the r -= 1
            #find if the nums[i] + nums[l] + nums[r] < 0 -> move the l += 1
            #if the next two consecutive equal:
                #we keep l moving forward the pointers 
        return res 