class MyQueue(object):

    def __init__(self):
        self.q1 =[]
        self.q2 =[]

    def push(self, x):
        """
        :type x: int
        :rtype: None
        """
        self.q1.append(x)
        
    def transfer(self):
        if len(self.q2) == 0:
            while self.q1:
                self.q2.append(self.q1.pop())

    def pop(self):
        """
        :rtype: int
        """
        self.transfer()
        val = self.q2.pop()
        return val
        

    def peek(self):
        """
        :rtype: int
        """
        self.transfer()
        return self.q2[-1]
        

    def empty(self):
        """
        :rtype: bool
        """
        return len(self.q1) == 0 and len(self.q2) == 0
        
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()