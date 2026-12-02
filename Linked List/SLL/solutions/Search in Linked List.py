'''Structure of Linked List Node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
'''

# https://www.geeksforgeeks.org/problems/search-in-linked-list-1664434326/1

class Solution:
    def searchKey(self, head, key):
        # Code here
        temp = head
        
        while (temp is not None):
            if temp.data == key:
                return True
            else:
                temp = temp.next
        return False


"""
T.C -> O(n)
S.C -> O(1)
Approach: Iterative the whole Linked list

"""