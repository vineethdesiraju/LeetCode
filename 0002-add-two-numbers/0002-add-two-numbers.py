# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy=ListNode()
        curr=dummy
        carry=0
        #say l1 is 1 1 1 1 and l2 is 1 1 1, then we go till l1 becomes none as its longer
        #but say we have 7 and 8, 7+8 is 15, we store 5, but the case will end coz both l1 and l1 are done, and we wont be able to add carry, so we should see if carry exists also
        while l1 or l2 or carry:
            #say v1 is 2, and v2 is 5, we add and get 7
            v1=l1.val if l1 else 0
            v2=l2.val if l2 else 0

            #say v1 is 7 , v2 is 7, we add and get 14, so we should get 4 and 1 as carry, so the next value should have carry added to it, and 0 added if carry is 0
            val=v1+v2+carry
            #the value of carry is val//10, say we have 14, 14//10 is 1, hence carry is 1
            carry= val//10
            #if we have 14, value is 4 and carry is 1, to get 4 we do val%10, 14%10 is 4
            val=val%10
            
            #the new value gets updated as a new node of a new list
            curr.next=ListNode(val)

            #increment all pointers as long as all are not none
            curr=curr.next
            l1=l1.next if l1 else None
            l2=l2.next if l2 else None

        return dummy.next
            
             