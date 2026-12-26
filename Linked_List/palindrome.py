
class Node:
    def __init__(self,data:int):
        self.data = data
        self.next = None


def addToHead(head:Node, data:int):
    newnode = Node(data)
    newnode.next = head
    return newnode


def addToTail(tail:Node, data:int):
    newnode = Node(data)
    tail.next = newnode
    return newnode


def printLinkedList(head:Node):
    if head is None:
        return None

    iter = head
    while iter is not None:
        print(iter.data,end=" ")
        iter = iter.next
    print()


def reverseLinkedList(head:Node):

    curr = head
    prev = None
    next = None

    while curr is not None:
        next = curr.next
        curr.next = prev
        prev = curr
        curr = next

    return prev



def findMiddleNode(head:Node):
    if head is None or head.next is None:
        return head

    slow = head
    fast = head.next

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

    return slow


def checkIfPalindrome(head:Node):

    if head is None or head.next is None:
        return True

    middle = findMiddleNode(head)
    second_half = reverseLinkedList(middle.next)

    temp = head
    current = second_half

    try:
        while current is not None:
            if temp.data != current.data:
                return False
            temp = temp.next
            current = current.next

    finally:
        middle.next = reverseLinkedList(second_half)

    return True


def main():
    head = Node(8)
    tail = head

    tail = addToTail(tail,8)
    tail = addToTail(tail,8)
    tail = addToTail(tail,8)
    tail = addToTail(tail,8)
    

    answer = checkIfPalindrome(head)

    if answer is True:
        print("Is Palindrome")
    else:
        print("not palindrome")


if __name__ == "__main__":
    main()
