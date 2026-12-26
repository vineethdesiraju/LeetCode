# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeNodes(self, head: ListNode | None) -> ListNode | None:
        dummy=ListNode(0)
        tail=dummy
        curr=head.next
        summ=0
        while curr:
            if curr.val!=0:
                summ+=curr.val
                curr=curr.next
            else:
                tail.next=ListNode(summ)
                tail=tail.next
                summ=0
                curr=curr.next
        return dummy.next



        