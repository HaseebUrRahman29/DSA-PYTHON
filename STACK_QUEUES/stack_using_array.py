#STACK USING ARRAY(geeksforgeeks)
class myStack:
    def __init__(self, n):
        # Define Data Structures
        self.items=[]
        self.n=n

    
    def isEmpty(self):
        # Check if stack is empty
        return len(self.items)==0

    
    def isFull(self):
        # Check if stack is full
        return len(self.items)==self.n

    
    def push(self, x):
        # Insert x at the top of the stack
        if not self.isFull():
            self.items.append(x)

    
    def pop(self):
        # Removes an element from the top of the stack
        if not self.isEmpty():
            return self.items.pop()
        else:
            return -1
            
    
    def peek(self):
        # Returns the top element of the stack
        if not self.isEmpty():
            return self.items[-1]
        else:
            return -1