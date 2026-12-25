class Node:
    def __init__(self,prev=None,item=None,next=None):
        self.prev = prev
        self.item = item
        self.next = next
        
class DLL:
    def __init__(self,start=None):
        self.start = start
    
    def is_empty(self):
        return self.start == None
    
    def insert_at_start(self,data):
        new_node = Node(item=data)
        if self.start is None:
            self.start = new_node
        
        else:
            new_node.next = self.start
            self.start.prev = new_node
            self.start = new_node
            
    def insert_at_last(self,data):
        new_node = Node(item=data)
        if self.start is None:
            self.start = new_node
        else:
            temp = self.start
            while temp.next is not None:
                temp = temp.next
            temp.next = new_node
            new_node.prev = temp
        
    def search(self,data):
        temp = self.start
        while temp is not None:
            if temp.item == data:
                return temp
            temp = temp.next
        return None
    
    def insert_after(self,temp,data):
        if temp is not None:
            new_node = Node(item=data)
            
            if temp.next is not None:
                temp.next.prev = new_node
                new_node.next = temp.next
            
            temp.next = new_node
            new_node.prev = temp
    
    def print_list(self):
        temp = self.start
        while temp is not None:
            print(temp.item,end=" ")
            temp = temp.next
        print()
        
    def delete_first(self):
        if self.start is not None:
            if self.start.next is not None:
                self.start.next.prev = None
            self.start = self.start.next
            
    def delete_last(self):
        if self.start is not None:
            temp = self.start
            while temp.next is not None:
                temp = temp.next
            if temp.prev is not None:
                temp.prev.next = None
            else:
                self.start = None
                
    def delete_item(self,data):
        if self.start is not None:
            temp = self.start
            while temp is not None:
                if temp.item == data:
                    if temp.prev is not None:
                        temp.prev.next = temp.next
                    else:
                        self.start = temp.next
                        
                    if temp.next is not None:   
                        temp.next.prev = temp.prev
                    
                    return 
                temp = temp.next
            
    def __iter__(self):
        return DLLIterator(self.start)

class DLLIterator:
    def __init__(self,start):
        self.current = start
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if not self.current:
            raise StopIteration
        data = self.current.item
        self.current = self.current.next 
        return data
    
myList = DLL()
myList.insert_at_start(10)
myList.insert_at_last(20)
myList.insert_after(myList.search(10),15)
for x in myList:
    print(x,end=" ")