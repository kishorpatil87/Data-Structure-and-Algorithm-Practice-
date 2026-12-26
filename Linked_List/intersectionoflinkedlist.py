class ListNode:
    def __init__(self, data: int):
        self.val = data
        self.next = None

class Solution:
    def __IntersectionNode(self, headA: ListNode, headB: ListNode):

        if headA is None or headB is None:
            return None

        list1 = headA
        list2 = headB

        while list1 is not list2:
            if list1 is None:
                list1 = headB
            else:
                 list1 = list1.next
            
            if list2 is None:
                list2 = headA
            else:
                 list2 = list2.next
        
        return list1

def main():
    shared = ListNode(8)
    shared.next = ListNode(10)

    head_a = ListNode(1)
    head_a.next = ListNode(2)
    head_a.next.next = shared

    head_b = ListNode(3)
    head_b.next = ListNode(4)
    head_b.next.next = ListNode(5)
    head_b.next.next.next = shared

    intersection = Solution().getIntersectionNode(head_a, head_b)
    if intersection is None:
        print("No intersection")
    else:
        print(f"Intersection at node with value {intersection.val}")


if __name__ == "__main__":
    main()