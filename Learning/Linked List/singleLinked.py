class Node:
    def __init__(self,val):
        self.val = val
        self.next: Node | None = None

node1 = Node(5)
node2 = Node(10)
node3 = Node(7)
node4 = Node(8)

node1.next = node2
node2.next = node3
node3.next = node4

# print(node1.next.val,node2.val)

class SLL:
    def __init__(self):
        self.head: Node | None = None
          
    def append(self,val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
        
        else:
            curr = self.head
            while curr.next != None:
                curr = curr.next
            curr.next = new_node 
    
    def traveral(self):
        if self.head is None:
            print("SLL is empty")
            
        else:
            curr = self.head 
            while (curr is not None):
                print(curr.val,end=" ")
                curr = curr.next
            print()
            
    def insert(self,index,value):
        new_node = Node(value)
        
        if index == 0:
            new_node.next = self.head
            self.head = new_node
        
        else:
            prev_node = None
            curr = self.head
            i = 0
            while (i<index and curr is not None):
                prev_node = curr
                curr = curr.next
                i += 1
                
            prev_node.next = new_node #type: ignore
            new_node.next = curr 
        
    # def delete(self,index):   
    #     if index == 0:
    #         self.head = self.head.next 
    #     else:
    #         curr = self.head
    #         prev = None
    #         i = 0
    #         while (i<index and curr is not None):
    #             prev = curr
    #             curr = curr.next
    #             i += 1
    #         if curr is None:
    #             print("Index is out Range")
    #         else:
    #             prev.next = curr.next
        
    def delete(self,val):
        temp = self.head
        
        if temp.next is not None: #type: ignore
            if temp.val == val: #type: ignore
                self.head = temp.next #type: ignore
                return 
            else:
                found = False
                prev = None
                while temp is not None:
                    if temp.val == val:
                        found = True
                        break
                    prev = temp
                    temp = temp.next
                
                if found:
                    prev.next = temp.next #type: ignore
                    return 
                else:
                    print("Node not found")
    
    def get(self,index):
        curr = self.head 
        i = 0
        while (i<index and curr is not None):
            curr = curr.next
            i += 1
        if curr is not None:
            print(curr.val)
        else:
            print('-1')
    
    def addAtHead(self,val):
        curr = self.head
        node = Node(val)
        if curr is None:
            self.head = node
        else:
            node.next = curr
            self.head = node
    
    def addAtTail(self, val: int) -> None:
        curr = self.head
        node = Node(val)
        if curr is None:
            self.head = node
        else:
            while curr.next is not None:
                curr = curr.next
            curr.next = node
    
    def addAtIndex(self, index: int, val: int) -> None:
        node = Node(val)
        curr = self.head
        if index ==  0:
            node.next = self.head
            self.head = node
            
        else:
            i = 0
            prev = None
            while (i<index and curr is not None):
                prev = curr
                curr = curr.next
                i += 1
            if (i==index):                
                prev.next = node #type: ignore
                node.next = curr
    
    def deleteAtIndex(self, index: int) -> None:
        if index == 0:
            self.head = self.head.next  #type: ignore
        else:
            curr = self.head
            i = 0
            prev = None
            while (i<index and curr is not None):
                prev = curr
                curr = curr.next
                i += 1
            if (i==index and curr is not None):
                prev.next = curr.next #type: ignore
            
        
sll = SLL()
sll.append(5)
sll.append(8)
sll.append(7)
sll.append(10)
sll.traveral()
sll.addAtHead(4)
sll.addAtTail(11)
sll.traveral()
sll.deleteAtIndex(6)
sll.traveral()

