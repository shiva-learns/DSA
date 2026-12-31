
# class Solution:
#     def hasCycle(self, head: Optional[ListNode]) -> bool:
#         slowPtr = head
#         fastPtr = head

#         while (fastPtr != None and fastPtr.next != None):
            
#             slowPtr = slowPtr.next
#             fastPtr = fastPtr.next.next

#             if (slowPtr == fastPtr):
#                 return True
        
#         return False


# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

# class Solution:
#     def hasCycle(self, head: Optional[ListNode]) -> bool:
#         st = set()
#         curr = head
#         while curr is not None:
#             if curr in st:
#                 return True
#             st.add(curr)
#             curr = curr.next
#         return False
"""
T.C -> O(n)
S.C -> O(n)
Approach: Using hashset to store Node, and checking,
    whether node is already present if present means,
    Cycle is present
"""

class Solution:
    def hasCycle(self, head):
        slow = head
        fast = head
        while fast is not None and fast.next is not None:
            fast = fast.next.next
            slow = slow.next
            if fast == slow:
                return True
        return False

"""
T.C -> O(n)
S.C -> O(1)
Approach: Floyd’s Cycle Detection
Slow and Fast pointer, if they meet means there's cycle exist
"""