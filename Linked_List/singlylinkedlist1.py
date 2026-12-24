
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


def insertAtPosition(head, tail, data: int, position: int):
    if position < 1:
        raise IndexError("position out of range")

    if position == 1:
        head = insertAtHead(head, data)
        if tail is None:
            tail = head
        return head, tail

    if head is None:
        raise IndexError("position out of range")

    current = head
    current_position = 1
    while current_position < position - 1:
        if current.next is None:
            raise IndexError("position out of range")
        current = current.next
        current_position += 1

    new_node = Node(data)
    new_node.next = current.next
    current.next = new_node
    if new_node.next is None:
        tail = new_node

    return head, tail


def deleteNode(position: int, head):
    if position < 1 or head is None:
        raise IndexError("position out of range")

    if position == 1:
        new_head = head.next
        head.next = None
        return new_head

    previous = head
    current_position = 1
    while current_position < position - 1 and previous.next is not None:
        previous = previous.next
        current_position += 1

    node_to_delete = previous.next
    if node_to_delete is None:
        raise IndexError("position out of range")

    previous.next = node_to_delete.next
    node_to_delete.next = None
    return head


def detectloop(head):
    visited = set()
    current = head

    while current is not None:
        if current in visited:
            return True
        visited.add(current)
        current = current.next

    return False


def isCircular(head):
    if head is None:
        return False

    current = head.next
    while current is not None and current is not head:
        current = current.next

    return current is head


def floydDetectLoopAlgo(head):
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return slow

    return None


def getStartingNode(head):
    meeting_point = floydDetectLoopAlgo(head)
    if meeting_point is None:
        return None

    current = head
    while current is not meeting_point:
        current = current.next
        meeting_point = meeting_point.next

    return current


def removeLoop(head):
    loop_start = getStartingNode(head)
    if loop_start is None:
        return

    loop_end = loop_start
    while loop_end.next is not loop_start:
        loop_end = loop_end.next

    loop_end.next = None


def main():
    head = Node(10)
    tail = head

    tail = insertAtTail(tail, 12)
    tail = insertAtTail(tail, 15)

    head, tail = insertAtPosition(head, tail, 22, 4)

    tail.next = head.next

    print(f"head {head.data}")
    print(f"tail {tail.data}")

    if floydDetectLoopAlgo(head) is not None:
        print("Cycle is present")
    else:
        print("no cycle")

    loop = getStartingNode(head)
    if loop is not None:
        print(f"loop starts at {loop.data}")

    removeLoop(head)
    printLinkedList(head)


if __name__ == "__main__":
    main()