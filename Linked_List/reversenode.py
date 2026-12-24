
from typing import Optional

class Node:

    def __init__(self,data:int,next:Optional["Node"] = None ):
        self.data = data
        self.next = next

def reverseLinkedList(head:Optional["Node"]):

    current = head
    prev = None

    while current is not None:
        next = current.next
        current.next = prev
        prev = current
        current = next

    return prev


def printLinkedList(head:Optional["Node"]):
    temp = head

    while temp is not None:
        print(temp.data, end=" ")
        temp = temp.next
    print()
    

def main():
    head = Node(8)
    head.next = Node(3)
    head.next.next = Node(5)
    head.next.next.next = Node(8)

    print("original linked list before the reversing :", end=" ")
    printLinkedList(head)

    head = reverseLinkedList(head)

    print("original linked list after the reversing :", end=" ")
    printLinkedList(head)


if __name__ == "__main__":
    main()