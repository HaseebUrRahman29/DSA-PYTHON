#VALID PARENTHESES(LEETCODE:20)
class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack=[]
        for brackets in s:
            if brackets=="(" or brackets=="{" or brackets=="[":
                stack.append(brackets)
            else:
                if len(stack)==0:
                    return False
                ch=stack.pop()
                if(
                    (brackets==")" and ch=="(") or (brackets=="}" and ch=="{") or (brackets=="]" and ch=="[")
                ):
                    continue
                else:
                    return False
        return len(stack)==0

        #TC=O(n)
        #SC=O(n)