class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

# https://www.geeksforgeeks.org/problems/create-a-doubly-linked-list-from-a-given-array/1
class Solution:

    
    def createDLL(self, arr):
       # code here
       
        head = Node(arr[0])
        curr = head    
        for i in range(1,len(arr)):
            new_node = Node(arr[i])
            curr.next = new_node #type: ignore
            new_node.prev = curr #type: ignore
            curr = new_node
        return head

"""

T.C -> O(n)
S.C -> O(1)
Approach: 
Iterative Traversal

"""