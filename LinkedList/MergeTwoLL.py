from LeetCode_Practice_Exercises.LinkedList.ReverseLinkedList import ListNode


class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if list1 is None and list2 is None:
            return None
        dummy = ListNode()
        temp = dummy
        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                temp.next = list1
                temp = temp.next
                list1 = list1.next
            else:
                temp.next = list2
                temp = temp.next
                list2 = list2.next
        if list1 is not None:
            while list1 is not None:
                temp.next = list1
                temp = temp.next
                list1 = list1.next
        elif list2 is not None:
            while list2 is not None:
                temp.next = list2
                temp = temp.next
                list2 = list2.next
        return dummy.next




