#GENERATE ALL SUBSEQUENCES(LEETCODE 73)
class Solution(object):

    def solve(self,index,subset,result,nums):
        if index>=len(nums):
            result.append(subset[:])
            return
        subset.append(nums[index])
        self.solve(index+1,subset,result,nums)
        subset.pop()
        self.solve(index+1,subset,result,nums)

        
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        result=[]
        self.solve(0,[],result,nums)
        return result