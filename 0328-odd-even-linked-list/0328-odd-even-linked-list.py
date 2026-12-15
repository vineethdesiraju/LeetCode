# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None: 
        #check this coz we are taking even=head.next
        if not head:
            return None
        #keep doing odd.next=even.next, so that the odd points to the next of the even thats odd
        odd=head #1
        even=head.next #2
        even_head=even #save this value so that we can join odd and even later
        while even and even.next: #even is always a step ahead of odd
            #1 points to 3, and then odd goes to 3, 3 points to 5, and odd goes to 5
            odd.next=even.next
            odd=odd.next
            #2 points ot 4, and then even goes to 4
            even.next=odd.next
            even=even.next
        odd.next=even_head #stich the values
        return head
        #initially odd has 1 and even has 2, so 1 connects to 3, 2 is accessed by even , connects to  4, 3 connects to 5, now to connect 5 to 2 we would need something to hold 2, hence initially we take even_head = even

 
        