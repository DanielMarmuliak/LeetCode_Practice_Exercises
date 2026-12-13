# Level: medium
class MinStack(object):

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, value):
        """
        :type value: int
        :rtype: None
        """
        if len(self.stack) == 0:
            self.min_stack.append(value)
        else:
            if self.min_stack[-1] >= value:
                self.min_stack.append(value)
        self.stack.append(value)

    def pop(self):
        """
        :rtype: None
        """
        if self.stack[-1] == self.min_stack[-1]:
            self.min_stack.pop()
        self.stack.pop()

    def top(self):
        """
        :rtype: int
        """
        return self.stack[-1]

    def getMin(self):
        if len(self.min_stack) != 0:
            return self.min_stack[-1]
        else:
            return -1
