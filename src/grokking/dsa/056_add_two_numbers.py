class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

class Solution056:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)



    def __get_ll_length(self, head):
        ref = head
        length = 0
        while ref is not None:
            ref = ref.next
            length+=1
        return length

    def __append_zero__(self,head, zero):
        new_head = head
        while new_head is not None and new_head.next is not None:
            new_head = new_head.next

        while zero > 0:
            new_head.next = ListNode(0)
            new_head = new_head.next
            zero-=1
        return head


    def addTwoNumbers(self,l1, l2):
        len_1 = self.__get_ll_length(l1)
        len_2 = self.__get_ll_length(l2)
        if len_1 < len_2:
            l1 = self.__append_zero__(l1,(len_2-len_1))
        else:
            l2 = self.__append_zero__(l2, (len_1-len_2))
        res = ListNode(-1)
        res_ref = res
        carry = 0
        while l1 is not None and l2 is not None:
            sum = (l1.val + l2.val + carry)
            carry = (sum//10)
            add_val = (sum%10)
            res_ref.next = ListNode(add_val)

            res_ref = res_ref.next
            l1 = l1.next
            l2 = l2.next

        if carry > 0:
            res_ref.next = ListNode(carry)
        return res.next

if __name__ == '__main__':
    s56 = Solution056()
    l1 = ListNode(8)


    l2 = ListNode(9)
    l2.next = ListNode(9)


    res = s56.addTwoNumbers(l1,l2)
    while res is not None:
        print(res.val,end='')
        res = res.next
    print('\n')