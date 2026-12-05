# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        


        if head is None or head.next is None:
            return head

        dummy = ListNode(-1)
        dummy.next = head

        fir = head
        sec = head.next
        tem = None
        pointer = dummy

        while fir is not None and sec is not None:
            tem = sec.next

            sec.next = fir
            fir.next = tem
            pointer.next = sec
            pointer = fir

            fir = tem

            if fir is not None:
                sec = fir.next
            else:
                sec = None

        return dummy.next