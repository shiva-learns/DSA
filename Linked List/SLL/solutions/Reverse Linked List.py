# https://leetcode.com/problems/reverse-linked-list/

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# class Solution:
#     def __init__(self):
#         self.start = None

#     def insert_at_head(self,data):
#         new_node = ListNode(val=data)
#         if self.start is None:
#             self.start = new_node
#         else:
#             curr = self.start
#             new_node.next = self.start
#             self.start = new_node
    
#     def reverseList(self, head: ListNode | None) -> ListNode | None:
#         new_list = []

#         curr = head
#         while curr is not None:
#             data = curr.val
#             self.insert_at_head(data)
#             curr = curr.next
        
#         return self.start

"""
T.C -> O(n)
S.C -> O(n)
Approach: Reversal using Auxiliary Linked List (Insertion at Head)
"""


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        next_node = None
        curr = head
        new_head = None
        while curr is not None:
            next_node = curr.next
            curr.next = prev

            prev = curr
            new_head = prev
            curr = next_node

        return new_head


"""
T.C -> O(n)
S.C -> O(1)
Approach: Iterative Reversal using Three Pointers (In-place Reversal)
"""


