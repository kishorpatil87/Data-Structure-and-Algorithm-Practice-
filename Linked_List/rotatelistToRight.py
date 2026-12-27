
class Solution:

    def reverseLinkedList(self, head):
        prev = None
        curr = head

        while curr:
            nextNode = curr.next
            curr.next = prev
            prev = curr
            curr = nextNode

        return prev

    def rotateRight(self, head, k):

        if not head or not head.next or k == 0:
            return head

        
        count = 0
        iterator = head

        while iterator:
            count += 1
            iterator = iterator.next

        k = k % count

        if k == 0:
            return head

        reversedHead = self.reverseLinkedList(head)

        curr = reversedHead
        prev = None

        for _ in range(k):
            nextNode = curr.next
            curr.next = prev
            prev = curr
            curr = nextNode

        firstPart = prev

        secondPart = self.reverseLinkedList(curr)

        tail = firstPart

        while tail.next:
            tail = tail.next

        tail.next = secondPart

        return firstPart
