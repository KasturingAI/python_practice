class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution011:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def reverse(self,head:ListNode):
        prev = None
        curr = head
        while curr is not None:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        return prev

if __name__ == '__main__':
    s11 = Solution011()
    print(s11.reverse(None))

