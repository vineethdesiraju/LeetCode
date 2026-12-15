# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        #find mid, reverse the second half, and then keep linking alternatively
        slow=head
        fast=head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        #start reversing
        curr=slow.next
        slow.next=None #slow.next = None breaks the bridge between the first half and the second half so they become two separate lists.
        prev=None
        while curr:
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        #head is start of first half, prev is start of the reversed second half
        dummy=ListNode(0)
        temp=dummy #now keep adding 1 value from first half and second half to this new list
        first=head
        second=prev
        while first and second:
            temp.next=first
            first=first.next
            temp=temp.next

            temp.next=second
            second=second.next
            temp=temp.next

        temp.next=first #in odd length list, second starts at the 4th element, so first will always be equal or longer then second, so if there are any elements left, itll be in first

        #In 1 -> 2 -> 3 -> 4 -> 5:
#1. When your fast/slow loop finishes, slow is standing right on node 3.
#2. Right now, node 3 is pointing to 4 (3.next is 4).
#3. In the final reordered list (1 -> 5 -> 2 -> 4 -> 3 -> None), node 3 is the very last node, so 3.next must be None!
        