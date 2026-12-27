class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:

#same as leetcode 2, in this case, reverse both ll first, and then its the same as leetcode 2
        curr1 = l1
        curr2 = l2
        prev1 = None
        prev2 = None

        while curr1:
            next1 = curr1.next
            curr1.next = prev1
            prev1 = curr1
            curr1 = next1

        while curr2:
            next2 = curr2.next
            curr2.next = prev2
            prev2 = curr2
            curr2 = next2

        # 1. Point l1 and l2 to the new reversed heads!
        l1 = prev1
        l2 = prev2

        val = 0
        carry = 0  # 2. Initialize carry
        dummy = ListNode(0)
        curr = dummy

        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            val = val1 + val2 + carry
            carry = val // 10
            val = val % 10

            curr.next = ListNode(val)
            curr = curr.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next 

#reverse the final ans
        curr3 = dummy.next
        prev3 = None
        while curr3:
            next3 = curr3.next
            curr3.next = prev3
            prev3 = curr3
            curr3 = next3

        # 5. Return the new head of the reversed result
        return prev3
