class Solution:

  def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
    d = head
    while d and d.next:
      if d.val == d.next.val:
        d.next = d.next.next
      else:
        d = d.next
    return head