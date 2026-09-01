class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        
class LinkedList:
    def __init__(self):
        self.head = None
    
    def display(self):
        temp = self.head
        if not temp:
            print("List is Empty!!!")
            return
        
        while temp:
            print(temp.data, end= " -> ")
            temp = temp.next
        print("None")


#Main for LL visualisation

L = LinkedList()

n1 = Node(10)
n2 = Node(20)
n3 = Node(30)

L.head = n1
n1.next = n2
n2.next = n3

L.display()