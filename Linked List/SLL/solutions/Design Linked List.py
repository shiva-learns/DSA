# https://leetcode.com/problems/design-linked-list/

class Node:
    def __init__(self,val):
        self.val = val
        self.next = None
    

class MyLinkedList:

    def __init__(self):
        self.head = None
        

    def get(self, index: int) -> int:
        curr = self.head
        i = 0
        while (i<index and curr is not None):
            curr = curr.next
            i+=1
        
        if curr is not None:
            return curr.val
        return -1
        

    def addAtHead(self, val: int) -> None:
        curr = self.head
        node = Node(val)
        if curr is None:
            self.head = node
        else:
            node.next = curr  #type: ignore
            self.head = node
        

    def addAtTail(self, val: int) -> None:
        curr = self.head
        node = Node(val)
        if curr is None:
            self.head = node
        else:
            while curr.next is not None:
                curr = curr.next
            curr.next = node  #type: ignore
        

    def addAtIndex(self, index: int, val: int) -> None:
        node = Node(val)
        curr = self.head
        if index ==  0:
            node.next = self.head  #type: ignore
            self.head = node
        else:
            i = 0
            prev = None
            while (i<index and curr is not None):
                prev = curr
                curr = curr.next
                i += 1
            if (i==index):
                prev.next = node  #type: ignore
                node.next = curr  #type: ignore
        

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
                prev.next = curr.next  #type: ignore

        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)
