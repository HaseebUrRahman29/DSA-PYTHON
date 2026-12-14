#COMBINATION SUM
class Solution(object):
    def solve(self,index,total,result,candidates,target,subset):
        if total==target:
            result.append(list(subset))
            return
        elif index >= len(candidates):
            return
        elif total > target:
            return
        add=total+candidates[index]
        subset.append(candidates[index])
        self.solve(index,add,result,candidates,target,subset)
        add=total
        subset.pop()
        self.solve(index+1,add,result,candidates,target,subset)
        
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        result=[]
        subset=[]
        self.solve(0,0,result,candidates,target,subset)
        return result

        #TC=O(2^t*k)
        #SC=O(t+k)