class Node:
    def __init__(self,val):
        self.prev = None
        self.val = val
        self.next = None
        
n1 = Node(10)
n2 = Node(15)
n3 = Node(8)
n1.next = n2 #type: ignore
n2.prev = n1 #type: ignore


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        
    # Insert at Head
    def insert_at_head(self,val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
        else:
            new_node.next = self.head #type: ignore
            self.head.prev = new_node #type: ignore
            self.head = new_node
            
    # append
    def append(self,val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
        else:
            curr = self.head
            while curr.next is not None:
                curr = curr.next 
            curr.next = new_node #type: ignore
            new_node.prev = curr #type: ignore
    
    def traveral(self):
            if self.head is None:
                print("DLL is empty")
                
            else:
                curr = self.head 
                while (curr is not None):
                    print(curr.val,end=" ")
                    curr = curr.next
                print()
                
    
    
    def insert_at(self,val,index):
        new_node = Node(val)
        if index == 0:
            self.head = new_node
        else:
            i = 0
            curr = self.head
            while (i<index and curr is not None):
                curr = curr.next
                i += 1
            
            
            if (curr is not None):
                prev = curr.prev
                
                prev.next = new_node #type: ignore
                new_node.prev = prev
                
                new_node.next = curr #type: ignore
                curr.prev = new_node #type: ignore
            
            # else:
            #     # insert at end
            #     curr = self.head
            #     i = 0
            #     while (i<index and curr.next is not None): #type: ignore
            #         curr = curr.next #type: ignore
            #         i += 1

            #     if (index-i<=1):
            #         curr.next = new_node #type: ignore
            #         new_node.prev = curr #type: ignore

            else:
                print("Index out of bound")

dll = DoublyLinkedList() #type: ignore
dll.insert_at_head(10)
dll.insert_at_head(5)
dll.insert_at_head(3)
dll.traveral()
dll.insert_at(6,2)
dll.traveral()