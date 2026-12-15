# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        #use dummy node whenevr we need to remove head or replace head
        #because if we dont delete head then we can return head, but if we delete head, we can keep prev at dummy and do prev.next do prev.next.next to remove head and return dummy.next as output
        dummy=ListNode(0,head)
        prev=dummy
        curr=head
        while curr:
            if curr.val==val: #if we got the value then make prev.next point to curr.next and then make curr go to next position
                prev.next=curr.next
                curr=curr.next
            else:#else just keeping moving curr and prev until we get the value
                prev=curr
                curr=curr.next
        return dummy.next
        