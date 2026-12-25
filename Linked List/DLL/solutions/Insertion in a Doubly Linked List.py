# https://www.geeksforgeeks.org/problems/insert-a-node-in-doubly-linked-list/1

''' Structure of Doubly Linked List Node '''
class Node:
	def __init__(self, data):
		self.data = data
		self.next = None
		self.prev = None


class Solution:
    
    def insertAtPos(self, head, p, x):
        # Code Here
        new_node = Node(x)
        temp = head
        i = 0
        while temp is not None:
            if i == p:
                break
            temp = temp.next
            i += 1
        
        if temp.next is None: #type: ignore
            temp.next = new_node #type: ignore
            new_node.prev = temp
        else:
            temp.next.prev = new_node #type: ignore
            new_node.next = temp.next #type: ignore
            
            temp.next = new_node #type: ignore
            new_node.prev = temp
        # print(i,temp.data,p)
        
        return head


"""
T.C -> O(1)
S.C -> O(1)
Approach -> Insertion using DLL Concept

"""