class Node:
    def __init__(self, data: int):
        self.data = data
        self.next = None


def insertAtHead(head, data: int):
    new_node = Node(data)
    new_node.next = head
    return new_node


def insertAtTail(tail, data: int):
    new_node = Node(data)
    tail.next = new_node
    return new_node


def printLinkedList(head):
    if head is None:
        print("list is empty")
        return

    temp = head
    while temp is not None:
        print(temp.data, end=" ")
        temp = temp.next
    print()

def reversekgroups(head,k):
    if head is None:
        return None

    cnt = 0
    curr = head
    prev = None
    next = None

    while curr is not None and cnt < k:
        next = curr.next
        curr.next = prev
        prev = curr
        curr = next
        cnt += 1

    if next is not None:
        head.next = reversekgroups(next,k)

    return prev



def main():
    head = Node(10)
    tail = head

    tail = insertAtTail(tail, 12)
    tail = insertAtTail(tail, 15)
    tail = insertAtTail(tail, 21)
    tail = insertAtTail(tail, 20)
    

    k = 2
    newnode = reversekgroups(head,k)
    printLinkedList(newnode)

if __name__ == "__main__":
    main()