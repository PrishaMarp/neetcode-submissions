# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head == None:
            return False
        elif head.next == None:
            return False
        slow = head.next
        fast = head.next.next
        while (slow != fast) and (fast != None) and (fast.next != None):
            slow = slow.next
            fast = fast.next.next
        if slow == fast:
            return True
        else:
            return False