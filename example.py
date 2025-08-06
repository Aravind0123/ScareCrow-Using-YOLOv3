class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class linkedlist:
    def __init__(self):
        self.head=None
    
    def insertinbegining(self,new_data):
        new_node=Node(new_data)
        new_node.next=self.head
        self.head=new_node
        
    def insertatend(self,new_data):
        new_node=Node(new_data)
        if self.head is None:
            self.head=new_node
            return
        last = self.head
        while last.next:
            last=last.next
        last.next=new_node
            
        
        
    def traverse(self):
        temp=self.head
        while temp:
            print(temp.data, end="->")
            temp=temp.next
        print("None")
        
        
node1=Node(10)
node2=Node(20)
node3=Node(30)

node1.next=node2
node2.next=node3

ll=linkedlist()
ll.head=node1

ll.insertinbegining(5)

ll.insertatend(50)

ll.traverse()

