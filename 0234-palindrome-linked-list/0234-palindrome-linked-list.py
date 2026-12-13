# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        #find mid point using fast and slow
        #reverse the second half using temp variable
        #now compare first half and second half 

        fast=head
        slow=head
        while fast!=None and fast.next!=None:
            fast=fast.next.next
            slow=slow.next
        #reverse second half
        prev=None
        curr=slow
        while curr:
            next_temp=curr.next
            curr.next=prev
            prev=curr
            curr=next_temp
        #check if first part and second part are same
        #now second part is reversed, so slow points to tail ,and prev points to start of the second half
        left=head
        right=prev
        while right: #because right can become none, left cant be none
            if left.val!=right.val:
                return False
            left=left.next
            right=right.next
        return True

          
        