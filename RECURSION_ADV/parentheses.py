#GENERATE PARENTHESES
class Solution(object):
    def solve(self,index,total,brackets,result,n):
        if index==len(brackets):
            if total==0:
                result.append("".join(brackets))
            return
        if total<0:
                return
        if total>len(brackets)//2:
                return
        brackets[index]="("
        Sum=total+1
        self.solve(index+1,Sum,brackets,result,n)
        brackets[index]=")"
        Sum=total-1
        self.solve(index+1,Sum,brackets,result,n)

    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        brackets=[""]*(n*2)
        result=[]
        self.solve(0,0,brackets,result,n)
        return result

        #TC=O(2^n)
        #SC=O(2n)