class Node:
    def __init__(self,Ticket_id):
        self.ticket_id=Ticket_id
        self.next=None
class Stack:
    def __init__(self):
        self.top=None

    def Push(self,Ticket_id):
        new_node=Node(Ticket_id)
        new_node.next=self.top
        self.top=new_node

    def display(self):
        if self.top is None:
            print("Stack is Empty")
            return
        temp=self.top
        while temp is not None:
            print(temp.ticket_id)
            temp=temp.next


    def pop(self):
        if self.top is None:
            print("Stack is Empty")
            return

        cancelled=self.top.ticket_id
        self.top=self.top.next
        print("Cancalled Ticket",cancelled)

    def search(self,key):
        if self.top is None:
            print("Stack is Empty")
            return

        temp=self.top
        while temp is not None:
            if temp.ticket_id==key:
                print("Ticket Found")
                return
            temp=temp.next
        print("Ticket Not found")

    def Count(self):
        counter=0
        if self.top is None:
            print("Stack is Empty")
            return

        temp=self.top
        while temp is not None:
            counter+=1
            temp=temp.next

        print("Ticket Count is ",counter)







s=Stack()

s.Push(101)
s.Push(102)
s.Push(103)
s.Push(104)
s.Push(105)

s.display()
# print("____After pop___")
# s.pop()
# s.display()
# s.search(103)
s.Count()