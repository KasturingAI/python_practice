class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

class Solution035:
    def __init__(self):
        pass
    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)


    def find_middle(self,head):
        slow = head
        fast = head
        while slow is not None and fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        return slow

    def __get__len(self,head):
        ref = head
        len_val = 0
        while ref is not None:
            len_val+=1
            ref = ref.next
        return len_val

    def deleteMiddle(self,head):
        if self.__get__len(head) == 1:
            return None
        middle_node = self.find_middle(head)
        ref = head
        prev = None
        while ref is not None:
            if ref == middle_node and prev is not None:
                prev.next = middle_node.next
                break
            prev = ref
            ref = ref.next
        return head