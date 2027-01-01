# https://leetcode.com/problems/linked-list-cycle-ii/
# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

# class Solution:
#     def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
#         set_list = set()
#         temp = head
#         while temp is not None:
#             if temp in set_list:
#                 return temp
#             set_list.add(temp)
#             temp = temp.next
#         return None
"""
T.C -> O(n)
S.C -> O(n)
Approach: Used hashset for accessing data in O(1), 
if node already exist in set means, that's where from the loop start
we are simply returning that node

"""

class Solution:
    def detectCycle(self, head):
        slow = head
        fast = head
        while fast is not None and fast.next is not None:
            fast = fast.next.next
            slow = slow.next
            if fast == slow:
                slow = head
                while slow != fast:
                    slow = slow.next
                    fast = fast.next
                return slow
        return None
"""
T.C -> O(n)
S.C -> O(1)
Approach: Using floyd's algorithm to find the loop,
after that changing the position of slow to head and fast from the 
where they meet, now they move one step where they meet is the,
loop starting point

"""