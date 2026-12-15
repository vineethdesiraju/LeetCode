# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        #if k=2, we swap 2 and 4 from example1, so if k=2 we go to second position, meaning 1 jump from head

        #first find length of list
        temp=head
        count=0
        while temp:
            temp=temp.next
            count+=1
        #move curr to the k value first and store the value in a temp variable
        curr1=head
        for _ in range(k-1):
            curr1=curr1.next
        #move curr2 to n-kth value
        curr2=head
        for _ in range(count-k):
            curr2=curr2.next
        curr1.val,curr2.val = curr2.val, curr1.val
        return head

            

        