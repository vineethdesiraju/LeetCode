# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        curr=head
        prev=None
        while curr:
            temp=curr.next
            curr.next=prev
            prev=curr
            curr=temp
        return prev



#temp points to next node of curr and prev points to previous node of curr
#we wont lose the connection of curr and next node coz temp is aldy pointing to next node
#so make the curr.next point to the prevoius node to reverse the arrow
#now move prev to curr node and curr to next node
#when the loop runs again the temp will point to the next node of curr 
        