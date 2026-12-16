# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        #use dummy coz head changes
         #say 1 2 3 4 
        dummy=ListNode(0,head)
        prev=dummy
         #always keep prev before the 2 pairs that are going to be swapped
         #in this case prev.next points to 1, and prev.mext.next points to 2
        while prev.next and prev.next.next: 
            #connect 1 to 3 and 2 to 1 so that 1 and 2 get swapped
            first=prev.next #first points to 1
            second=prev.next.next #second points to 2
            first.next=second.next #first points to 3
            second.next=first #second points to 1
            prev.next=second #dummy points to 2, so we finally have dummy->2->1, now we need prev to point to 1 to do the same for 3 and 4
            prev=first #prev points to first , so prev is at 1 to repeat the same thing for 3 and 4
        return dummy.next



        