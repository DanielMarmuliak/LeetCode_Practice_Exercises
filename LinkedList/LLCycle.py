class Solution(object):
    def hasCycle(self, head):
        """
        :type head: ListNode
        :rtype: bool
        """
        if head is None:
            return False
        faster = head.next
        slower = head
        while faster is not slower and faster is not None and faster.next is not None:
            faster = faster.next.next
            slower = slower.next
        if faster is None or faster.next is None or faster is not slower:
            return False
        return True

