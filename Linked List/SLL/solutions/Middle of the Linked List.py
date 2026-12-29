# https://leetcode.com/problems/middle-of-the-linked-list/
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

import math
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        curr = head
        count = 0
        while curr is not None:
            count += 1
            curr = curr.next
        mid = math.ceil(count/2)
        if count % 2 == 0:
            mid = mid + 1

        i = 1
        temp = head
        while temp is not None:
            if i == mid:
                return temp
            temp = temp.next
            i += 1
        

"""
T.C -> O(n)
S.C -> O(1)
Approach -> Two-Pass Traversal (Counting Nodes)

"""