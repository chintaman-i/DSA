class Node:
    def __init__(self, pid, name, quantity, price):
        self.next=None
        self.pid=pid
        self.name=name
        self.quantity=quantity
        self.price=price
        
class LinkedList:
    def __init__(self):
        self.head=None

    def insert(self, pid, name, quantity, price):
        new_node=Node(pid,name,quantity,price)

        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new_node
    def display(self):
        if self.head is None:
            print("List is empty")
            return
        temp=self.head
        while temp is not None:
            print("Product ID:",temp.pid)
            print("Product Name:",temp.name)
            print("Quantity:",temp.quantity)
            print("Price",temp.price)
            print("--------End-------")
            temp=temp.next


    def search(self,key):
        temp=self.head
        while temp is not None:
            if temp.pid==key:
                print("Product Found")
                print("Product ID:",temp.pid)
                print("Product Name:",temp.name)
                print("Quantity:",temp.quantity)
                print("Price",temp.price)
                print("--------End-------")
                return
            temp=temp.next
        print("Product Not Found")
    def update_quantity(self,key,new_quantity):
        temp=self.head
        while temp is not None:
            if temp.pid==key:
                temp.quantity=new_quantity
                print("Quantity Changed")
                return
            temp=temp.next
        print("Product Not Found")

    def delete(self,key):
        if self.head is None:
            print("Empty")
            return
        if self.head.pid==key:
            self.head=self.head.next
            print("Head Deletead")
            return

        temp=self.head
        while temp.next is not None:
            if temp.next.pid==key:
                temp.next=temp.next.next
                print("Product Deleted")
                return
            temp=temp.next
        print("Product Not Found")

    def max_price(self):
        if self.head is None:
            print("Empty")
            return
        
        m_price=self.head
        temp=self.head
        while temp is not None:
            if temp.price > m_price.price:
                m_price=temp
            temp=temp.next
        print("Maximum Price Produt")
        print("Product ID:",m_price.pid)
        print("Product Name:",m_price.name)
        print("Price:",m_price.price)

    def low_stock(self,limit):
        if self.head is None:
            print("Empty")
            return
        temp=self.head
        found=False
        while temp is not None:
            if temp.quantity <limit:
                print("Stock Low")
                print("Product ID:",temp.pid)
                print("Product Name:",temp.name)
                print("Quantity:",temp.quantity)
                print("Price",temp.price)
                found=True
                
            temp=temp.next
        if found==False:
            print("No Low stock products")
        



ll=LinkedList()
ll.insert(101, "Soap", 20, 40)
ll.insert(102, "Rice", 10, 60)
ll.insert(103, "Oil", 5, 150)

ll.display()
# print("---------End of Display after inserino------\n")
# # print("After Search\n")
# # ll.search(102)
# print("---------End of Display after update------\n")
# ll.update_quantity(102,100)
# ll.display()
# print("---------------\n")
# ll.delete(102)
# ll.display()
# ll.max_price()
ll.low_stock(10)