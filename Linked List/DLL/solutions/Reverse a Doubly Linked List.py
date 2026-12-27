# https://chatgpt.com/g/g-p-68b953169210819189bc7b372eabc7cd-coding/c/6b2be5c6-3bec-83ee-8cfe-33a392d0cab1

""" Structure of Doubly Linked List Node
class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
        self.prev = None
"""

# class Solution:
#     def __init__(self,start=None):
#         self.start = None
        
#     def insert_first(self,data):
#         new_node = Node(val=data)
#         if self.start is None:
#             self.start = new_node
#         else:
#             self.start.prev = new_node
#             new_node.next = self.start
#             self.start = new_node
    
#     def insert_last(self,data):
#         new_node = Node(val=data)
#         if self.start is None:
#             self.start = new_node
#         else:
#             temp = self.start
#             while temp.next is not None:
#                 temp = temp.next
#             temp.next = new_node
#             new_node.prev = temp
    
#     def reverse(self, head):
#         # code here
#         temp = head
#         while temp is not None:
#             item = temp.data
#             self.insert_first(item)
#             temp = temp.next
#         # head = self.start
#         return self.start  
"""
T.C -> O(n)
S.C -> O(n)
Approach: Make new doubly linked list and insert the 
element in the first position every time and return the
head of new list.   
"""


class Solution:
    def reverse(self, head):
        # code here
        curr = head
        new_head = None
        
        while curr is not None:
            next_node = curr.next
            
            curr.next = curr.prev
            curr.prev = next_node
            
            new_head = curr
            curr = next_node
        
        return new_head
        
"""
T.C -> O(n)
S.C -> O(1)
Approach: In-place Reversal using Two-Pointer Traversal

"""