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