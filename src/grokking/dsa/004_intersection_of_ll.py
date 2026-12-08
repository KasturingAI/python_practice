class Node:

    def __init__(self, data):
        self.data = data
        self.next = None



class Solution_004:
    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def __get__len__(self, head):
        length = 0
        ref = head
        while ref is not None:
            length+=1
            ref = ref.next
        return length

    def __move__by__(self,head, moves):
        while moves > 0:
            head = head.next
            moves-=1
        return head

    def getIntersectionNode(self, headA, headB):
        length_a = self.__get__len__(headA)
        length_b = self.__get__len__(headB)
        if length_a > length_b:
            headA = self.__move__by__(headA,(length_a-length_b))
        else:
            headB = self.__move__by__(headB,(length_b-length_a))
        while headA is not None and headB is not None:
            if headA == headB:
                return headB
            headA = headA.next
            headB = headB.next

        return None

