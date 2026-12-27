# # def bubble(arr):
# #     n=len(arr)
# #     for i in range(n):
# #         for j in range(0,n-i-1):
# #             if arr[j]>arr[j+1]:
# #                 temp=arr[j]
# #                 arr[j]=arr[j+1]
# #                 arr[j+1]=temp
# #     return arr
    
# # def binary(a,key):
# #     low=0
# #     high=len(a)-1
    
# #     while low<=high:
# #         mid=(low+high)//2
        
# #         if a[mid]==key:
# #             print("element found")
# #             break
# #         elif key>a[mid]:
# #             low=mid+1
# #         else:
# #             high=mid-1
# #     else:
# #         print("element not found")
                
# # a=[11,10,9,1010,1,0,]
# # s=bubble(a)
# # print(s)
# # binary(s,10)

# class node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None

# class Linkedlist:
#     def __init__(self):
#         self.head=None
    
#     def insert(self,data):
#         new_node=node(data)
#         if self.head is None:
#             self.head=new_node
        
#         else:
#             temp=self.head
            
#             while temp.next is not None:
#                 temp=temp.next
#             temp.next=new_node
        
#     def display(self):
#         if self.head is None:
#             print("List is empty")
        
#         else:
#             temp=self.head
#             while temp is not None:
#                 print(temp.data)
#                 temp=temp.next
        
#     def search(self, key):
#         if self.head is None:
#             print("List is empty")
#             return

#         temp = self.head

#         while temp is not None:
#             if temp.data == key:
#                 print("Number found")
#                 return

#             temp = temp.next

#         print("Element not found")
    
#     def delete(self, key):
#         if self.head is None:
#             print("List is empty")
#             return

#         if self.head.data == key:
#             self.head = self.head.next
#             print("Node Deleted")
#             return

#         temp = self.head

#         while temp.next is not None:
#             if temp.next.data == key:
#                 temp.next = temp.next.next
#                 print("Node Deleted")
#                 return

#             temp = temp.next

#         print("Value Not Found")
        
         
# ll = Linkedlist()

# ll.insert(10)
# ll.insert(20)
# ll.insert(30)

# ll.display()
# ll.search(20)
# ll.delete(20)
# ll.display()

import re
# text = "My contact number is 9876543210"
# res=re.findall(r'\d+',text)
# print(res)


# text = "Python is powerful"

# print(re.findall("Python",text))
# print(re.findall("powerful",text))

# text = "a aa aaa aaaa b ab abb"

# print(re.findall(r'a*',text))
# print(re.findall(r'a+',text))
# print(re.findall(r'a?',text))

# text = "PyThon123 Java456 C++"

# print(re.findall(r'[A-Z]',text))
# print(re.findall(r'[0-9]',text))
# print(re.findall(r'[A-Za-z]',text))

# text = """
# My name is Rahul.
# My email is rahul@gmail.com.
# Contact me at 9876543210.
# My alternate number is 9123456789.
# """

# print(re.findall(r'\b[A-Za-Z]',text))
# print(re.findall(r'\d+',text))

# text = "I like Apple, Mango and Banana"

# pattern = r"Apple|Mango"

# print(re.findall(pattern, text))

text = "I like Python and Java. Python is easy."
pattern=r"Python|Java"
print(re.findall(pattern,text))

print(re.findall(r"\bPython\b",text))

