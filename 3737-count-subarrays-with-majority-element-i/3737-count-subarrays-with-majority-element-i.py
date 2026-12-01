class Solution(object):
    def countMajoritySubarrays(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        c=0
        for i in range(len(nums)):
            t=0
            for j in range(i,len(nums)):
                if nums[j]==target:
                    t+=1
                l=j-i+1

                if 2*t>l:
                    c+=1
        return c