# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #say the entrance of loop is at distance m from head
        #say fast and slow meet at some point m+a
        #as fast travels in twice slows speend, it travels 2(m+a)
        #also when slow meets fast, fast must have travelled m distance before entering loop, and then looped in the loop for some x times, and met this slow at dist a from m
        #so fast travelled m+xc+a when slow travelled m+a and fast travlled double of slow
        #so m+xc+a =2(m+a), hence m=xc-a, hence the dist before entering loop is xc-a
        #hence if we start slow at head, and fast at the point where slow met fast(at dist m+a)
        #and if we move slow from head to a point where slow and fast meet, fast must have travlleld xc loops and m=xc-a, but fast is starting at point a so -a is considered


        #The math L = kC - D just proved a hidden symmetry: the straight path is guaranteed to be the exact same length as the remaining part of the loop (plus some full laps).

        slow = head
        fast = head
        
        # Phase 1: Check if a cycle exists
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            
            if slow == fast: #cycle exists
                # Phase 2: Find the entrance of the cycle
                slow = head
                while slow != fast:
                    slow = slow.next
                    fast = fast.next
                return slow
                
        return None
        
        