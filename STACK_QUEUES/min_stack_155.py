#MIN STACK(LEETCODE:155)
class MinStack(object):

    def __init__(self):
        self.stack=[]
        

    def push(self, value):
        """
        :type value: int
        :rtype: None
        """
        if len(self.stack)==0:
            self.stack.append([value,value])
        else:
            mini=min(value,self.stack[-1][1])
            self.stack.append([value,mini])
        

    def pop(self):
        """
        :rtype: None
        """
        if len(self.stack)>0:
            return self.stack.pop()
        else:
            return -1
        

    def top(self):
        """
        :rtype: int
        """
        if len(self.stack)>0:
            return self.stack[-1][0]
        else:
            return -1
        

    def getMin(self):
        """
        :rtype: int
        """
        if len(self.stack)>0:
            return self.stack[-1][1]

    #TC=O(1)
    #SC=O(n)
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()