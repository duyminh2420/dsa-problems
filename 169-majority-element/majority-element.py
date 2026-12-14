class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        #return the array of size n that appears more  than n/2 times, assume majority element always exists in the array, frequency of nums[i] > nums[i]/ 2, greedy keep the max
        res = 0
        count = {} #nums: frequency 
        #loop through the nums, first check the nums 
        if not nums:
            return []
        for i in range(len(nums)):
            count[nums[i]] = count.get(nums[i],0) + 1
            if count[nums[i]] > len(nums) /2:
                return nums[i]
