class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next


class Solution008:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)



    def detect_cycle(self,head):
        slow = head
        fast = head.next
        while slow is not None and fast is not None and fast.next is not None:
            if slow == fast:
                return True
            slow = slow.next
            fast = fast.next.next
        return False