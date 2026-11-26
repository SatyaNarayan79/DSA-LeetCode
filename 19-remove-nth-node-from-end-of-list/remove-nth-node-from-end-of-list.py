# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        me = head
        my_child = head

        for _ in range(n):
            my_child = my_child.next

        if my_child == None:
            head = head.next
            return head
        while my_child.next is not None:
            me = me.next
            my_child = my_child.next
        
        me.next = me.next.next
        return head    

                