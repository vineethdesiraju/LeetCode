# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        fast=head
        slow=head
        while fast!=None and fast.next!=None:
            slow=slow.next
            fast=fast.next.next
        curr=slow
        prev=None
        while curr:
            temp = curr.next
            curr.next=prev
            prev=curr
            curr=temp
        left=head
        right=prev
        summ=0
        maxx=0
        while right:
            summ = (left.val) +(right.val)
            maxx=max(maxx,summ)
            right=right.next
            left=left.next
        return maxx



        