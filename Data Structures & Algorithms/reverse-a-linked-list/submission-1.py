# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None
        new_head: Optional[ListNode] = ListNode(head.val)
        cur: Optional[ListNode] = head
        temp: Optional[ListNode] = None
        while cur and cur.next is not None:
            temp = ListNode(val = new_head.val, next = new_head.next)
            new_head = ListNode(val = cur.next.val, next = temp)
            cur = cur.next
        return new_head