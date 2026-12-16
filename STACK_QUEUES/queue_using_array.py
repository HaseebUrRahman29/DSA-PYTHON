#QUEUE USING ARRAY
class myQueue:
    def __init__(self, n):
        # Define Data Structures
        self.items=[]
        self.n=n

    
    def isEmpty(self):
        # Check if queue is empty
        if len(self.items)==0:
            return True
        else:
            return False

    
    def isFull(self):
        # Check if queue is full
        if len(self.items)==self.n:
            return True
        else:
            return False

    
    def enqueue(self, x):
        # Enqueue
        if len(self.items)<self.n:
            self.items.append(x)
        else:
            return -1
            
    
    def dequeue(self):
        # Dequeue
        if len(self.items)>0:
            self.items.pop(0)
        else:
            return -1

    
    def getFront(self):
        # Get front element
        if len(self.items)>0:
            return self.items[0]
        else:
            return -1
       
    
    def getRear(self):
        # Get rear element 
        if len(self.items)>0:
            return self.items[-1]
        else:
            return -1