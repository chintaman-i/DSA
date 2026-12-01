class Node:

    def __init__(self,patient_id,name,priority):
        self.patient_id=patient_id
        self.name=name
        self.priority=priority
        self.next=None

class PriorityQueue:
    def __init__(self):
        self.front=None

    def enqueue(self,patient_id,name,priority):
        new_node=Node(patient_id,name,priority)

        if self.front is None:
            self.front=new_node
            return

        if priority <self.front.priority:
            new_node.next=self.front
            self.front=new_node
            return
        temp=self.front

        while temp.next is not  None:
            if priority < temp.next.priority:
                new_node.next=temp.next
                temp.next=new_node
                return
            temp=temp.next
        temp.next=new_node

    def dequeue(self):
        if self.front is None:
            print("Empty")
            return

        treated=self.front
        self.front=self.front.next
        print("Treated Patient ID:",treated.patient_id)
        print("Patient Name:",treated.name)
        print("Priority:",treated.priority)


    def dispaly_all(self):
        if self.front is None:
            print("empty")
            return

        temp=self.front
        while temp is not None:
            print("patientid",temp.patient_id)
            print("Name",temp.name)
            print("priority",temp.priority)
            print("-------")
            temp=temp.next
    def display_next(self):
        if self.front is None:
            print("empty Q")
            return

        temp=self.front
        print("patientid",temp.patient_id)
        print("Name",temp.name)
        print("priority",temp.priority)
        print("-------")
    


pq=PriorityQueue()

pq.enqueue(101,"Rahul",3)
pq.enqueue(102,"Rah",1)
pq.enqueue(103,"Rahu",2)
pq.enqueue(104,"ahul",1)
pq.dispaly_all()
pq.dequeue()
print("\n")
pq.display_next()
