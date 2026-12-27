
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:

    def addTwoNumber(self,l1,l2,carry):
        if l1 is None and l2 is None and carry == 0 :
            return None
        
        val1 = l1.val if l1 else 0
        val2 = l2.val if l2 else 0

        total = val1 + val2 + carry 
        datatoinsert = total % 10
        carry = total // 10

        node = ListNode(datatoinsert)
        node.next = self.addTwoNumber(l1.next if l1 else None,l2.next if l2 else None,carry)

        return node


    def addTwoNumbers(self, l1: ListNode, l2: ListNode):
        carry = 0 
        return self.addTwoNumber(l1,l2,carry)


    def printLinkedList(self,head:ListNode):

        iterator = head

        while iterator is not None:
            print(iterator.val,end=" ")
            iterator = iterator.next
        print()

            

def main():
    l1 = ListNode(1)
    l1.next = ListNode(2)
    l1.next.next = ListNode(9)

    l2 = ListNode(9)
    l2.next = ListNode(7)
    l2.next.next = ListNode(8)

    obj = Solution()


    l3 = obj.addTwoNumbers(l1,l2)
    obj.printLinkedList(l3)

if __name__ == "__main__":
    main()

        