#QUEUE USING 2 STACK(LEETCODE:232)
class MyQueue(object):

    def __init__(self):
        self.stack1=[]
        self.stack2=[]
        

    def push(self, x):
        """
        :type x: int
        :rtype: None
        """
        while self.stack1:
            self.stack2.append(self.stack1.pop())
        self.stack1.append(x)
        while self.stack2:
            self.stack1.append(self.stack2.pop())
        

    def pop(self):
        """
        :rtype: int
        """
        if self.stack1:
            return self.stack1.pop()
        else:
            return -1
        

    def peek(self):
        """
        :rtype: int
        """
        if self.stack1:
            return self.stack1[-1]
        else:
            return -1

    def empty(self):
        """
        :rtype: bool
        """
        if not self.stack1:
            return True
        else:
            return False


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()