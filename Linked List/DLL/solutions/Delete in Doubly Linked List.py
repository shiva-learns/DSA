# https://www.geeksforgeeks.org/problems/delete-node-in-doubly-linked-list/1
""" Structure of a Doubly Linked List Node """
class Node:
    def __init__(self, d):
        self.data = d
        self.prev = None
        self.next = None


class Solution:
    def delPos(self, head, k):
        # code here
        temp = head
        i = 1
        while temp is not None:
            if i == k:
                break
            temp = temp.next
            i += 1
        # temp.prev = 
        if temp.prev is not None: #type: ignore
            temp.prev.next = temp.next #type: ignore
        else:
            head = temp.next #type: ignore
        if temp.next is not None: #type: ignore
            temp.next.prev = temp.prev #type: ignore
        # print(i,k,temp.data)
        return head
        
"""
T.C -> O(n)
S.C -> O(1)

"""