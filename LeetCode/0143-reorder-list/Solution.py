# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        curr = head
        while curr.next and curr.next.next:
            nex = curr.next 
            point = curr
            prev = None
            while point.next:
                prev = point
                point = point.next 
            curr.next = point
            point.next = nex
            curr = nex
            prev.next = None
        