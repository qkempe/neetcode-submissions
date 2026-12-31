# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = set()
        cur = head
        isSeen = False
        while cur != None and not isSeen:
            if cur.next in seen:
                isSeen = True
            else:
                seen.add(cur)
            cur = cur.next
        return isSeen