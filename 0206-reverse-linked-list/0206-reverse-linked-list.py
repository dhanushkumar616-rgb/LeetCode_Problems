# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        dummy=ListNode(0)
        h=dummy
        a=[]
        while(head is not None ):
            a.append(head.val)
            head=head.next
        a.reverse()
        for n in a:
            b=ListNode(n)
            dummy.next=b
            dummy=dummy.next
        return h.next
