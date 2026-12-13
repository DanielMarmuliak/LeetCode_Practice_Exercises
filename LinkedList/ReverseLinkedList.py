# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):
    def reverseList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if head is None:
            return None
        prev = None
        temp = head
        while temp:
            after = temp.next
            temp.next = prev
            prev = temp
            temp = after
        head = prev
        return head
