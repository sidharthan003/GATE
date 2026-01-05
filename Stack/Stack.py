class Stack: 
    def __init__ (self):
        self.items = []

    def push(self, item):
        self.items.append(item)
        print(item, "Pushed to stack!!")

    def pop(self):
        if not self.is_empty():
            removed = self.items.pop()
            print(removed, "Popped from stack!!")
        else: 
            print("Stack is empty")

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            return "Stack is empty"
    
    def is_empty(self):
        return len(self.items) == 0
    
    def display(self):
        if self.is_empty():
            print("Stack is empty!!")
            return
        print("Stack Elements:")
        for item in reversed(self.items):
            print(item)
    def size(self):
        print("Stack size: ", len(self.items))

s = Stack()
s.push(10)
s.push(20)
s.push(30)
s.push(40)
s.push(50)
s.display()
s.size()
s.pop()
print("Top element", s.peek())
s.display()
s.size()