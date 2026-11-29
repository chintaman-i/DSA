class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class LinkedList:
    def __init__(self):
        self.head=None

    def insert(self,data):
        new_node=Node(data)

        if self.head is None:
            self.head=new_node

        else:
            temp=self.head

            while temp.next is not None:
                temp=temp.next
            temp.next=new_node

    def delete(self,value):
        if self.head is None:
            print("List is Empty")
            return
        if self.head.data==value:
            self.head=self.head.next
            print("Node Deleted")
            return
        temp=self.head
        while temp.next is not None:
            if temp.next.data==value:
                temp.next=temp.next.next
                print("Value Deleted")
                return
            temp=temp.next
        print("Value Not found")


    def display(self):
        temp=self.head

        while temp is not None:
            print(temp.data)
            temp=temp.next

    def search(self,key):
        temp=self.head

        while temp is not None:
            if temp.data==key:
                print("Value Found")
                
                return
            temp=temp.next
        print("Value not found")


    def update(self,key,new_value):
        temp=self.head

        while temp is not None:
            if temp.data==key:
                temp.data=new_value
                print("Changed value")
                return
            temp=temp.next

        print("Value not found to update")


    def maximum(self):

        if self.head is None:
            print("Empty List")
            return

        temp=self.head
        maximum_value=self.head.data
        while temp is not None:
            if temp.data >maximum_value:
                maximum_value=temp.data

            temp=temp.next
        print("Maximum value",maximum_value)


    def minimum(self):
        if self.head is None:
            print("List is empty")
            return
        temp=self.head
        minimum_value=self.head.data

        while temp is not None:
            if temp.data < minimum_value:
                minimum_value=temp.data
            temp=temp.next
        print("Minimum Value",minimum_value)
    def counter(self):
        count=0
        if self.head is None:
            print("Empty")
            return
        temp=self.head

        while temp is not None:
            count+=1
            temp=temp.next
        print("Count",count)
        
        

ll=LinkedList()
ll.insert(10)
ll.insert(30)
ll.insert(40)
ll.display()
# ll.delete(30)
# ll.display()
# ll.search(100)

# ll.update(50,100)
# ll.display()

ll.maximum()

ll.minimum()

ll.counter()