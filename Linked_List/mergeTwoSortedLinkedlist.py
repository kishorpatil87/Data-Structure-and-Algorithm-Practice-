

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

        
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:

        left =list1
        right = list2
        answer = ListNode(0)
        newanswer = answer

        while left is not None and right is not None:
            if left.val <= right.val:
                newanswer.next = ListNode(left.val)
                left = left.next
                newanswer = newanswer.next

            else:
                newanswer.next = ListNode(right.val)
                newanswer = newanswer.next
                right = right.next

        while left is not None:
            newanswer.next = ListNode(left.val)
            newanswer = newanswer.next
            left = left.next

        
        while right is not None:
            newanswer.next = ListNode(right.val)
            newanswer = newanswer.next
            right = right.next

        return answer.next

        