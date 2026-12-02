# https://www.geeksforgeeks.org/problems/count-nodes-of-linked-list/1

''' Structure of linked list Node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
'''
class Solution:
    def getCount(self, head):
        # code here
        
        temp = head
        
        i = 0
        while (temp is not None):
            temp = temp.next
            i += 1
        return i

"""
T.C -> O(n)
S.C -> O(1)
Approach: Iterative Appraoch

"""