class Node:
    def __init__(self, data: int):
        self.data = data
        self.prev: Node | None = None
        self.next: Node | None = None


def printLinkedList(head: Node | None) -> None:
    current = head
    while current is not None:
        print(current.data, end=" ")
        current = current.next
    print()


def getLength(head: Node | None) -> int:
    length = 0
    current = head
    while current is not None:
        length += 1
        current = current.next
    return length


def insertAtHead(
    tail: Node | None, head: Node | None, data: int
) -> tuple[Node, Node]:
    new_node = Node(data)
    if head is None:
        return new_node, new_node

    new_node.next = head
    head.prev = new_node
    return tail, new_node


def insertAtTail(
    tail: Node | None, head: Node | None, data: int
) -> tuple[Node, Node]:
    new_node = Node(data)
    if tail is None:
        return new_node, new_node

    tail.next = new_node
    new_node.prev = tail
    return new_node, head


def insertAtPosition(
    tail: Node | None, head: Node | None, position: int, data: int
) -> tuple[Node, Node]:
    if position < 1:
        raise IndexError("position out of range")
    if position == 1:
        return insertAtHead(tail, head, data)
    if head is None:
        raise IndexError("position out of range")

    current = head
    current_position = 1
    while current_position < position - 1:
        if current.next is None:
            raise IndexError("position out of range")
        current = current.next
        current_position += 1

    if current.next is None:
        return insertAtTail(tail, head, data)

    new_node = Node(data)
    new_node.next = current.next
    new_node.prev = current
    current.next.prev = new_node
    current.next = new_node
    return tail, head


def deleteNode(
    position: int, tail: Node | None, head: Node | None
) -> tuple[Node | None, Node | None]:
    if position < 1 or head is None:
        raise IndexError("position out of range")

    current = head
    current_position = 1
    while current_position < position:
        if current.next is None:
            raise IndexError("position out of range")
        current = current.next
        current_position += 1

    if current.prev is None:
        head = current.next
    else:
        current.prev.next = current.next

    if current.next is None:
        tail = current.prev
    else:
        current.next.prev = current.prev

    current.prev = None
    current.next = None
    return tail, head


def main() -> None:
    head = None
    tail = None

    printLinkedList(head)

    tail, head = insertAtHead(tail, head, 11)
    printLinkedList(head)
    print(f"head  {head.data}")
    print(f"tail  {tail.data}")

    tail, head = insertAtHead(tail, head, 13)
    printLinkedList(head)
    print(f"head  {head.data}")
    print(f"tail  {tail.data}")

    tail, head = insertAtHead(tail, head, 8)
    printLinkedList(head)
    print(f"head  {head.data}")
    print(f"tail  {tail.data}")

    tail, head = insertAtTail(tail, head, 25)
    printLinkedList(head)
    print(f"head  {head.data}")
    print(f"tail  {tail.data}")

    tail, head = insertAtPosition(tail, head, 2, 100)
    printLinkedList(head)
    print(f"head  {head.data}")
    print(f"tail  {tail.data}")

    tail, head = insertAtPosition(tail, head, 1, 101)
    printLinkedList(head)
    print(f"head  {head.data}")
    print(f"tail  {tail.data}")

    tail, head = insertAtPosition(tail, head, 7, 102)
    printLinkedList(head)
    print(f"head  {head.data}")
    print(f"tail  {tail.data}")

    tail, head = deleteNode(7, tail, head)
    printLinkedList(head)
    print(f"head  {head.data}")
    print(f"tail  {tail.data}")


if __name__ == "__main__":
    main()
