class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        #check for loop, use fast and slow pointer, and return the entrance of the loop
        #A loop happens because two different indices point to the exact same next index—which is only possible when a number is duplicated in the array.
        # say 2 3 1 1, idx 0 has 2, 1 has 3, 2 has 1 and 3 has 1
        #say we start at 0, nums[0] is 2, nums[2] is 1, nums[1] is 3, nums[3] is 1, nums[1] is 3, and infinite loop
        #the loop extsts because 2 different indices point at a same value
        slow=0
        fast=0
        while True:
            slow=nums[slow]
            fast=nums[nums[fast]]
            if slow==fast:
                break
        #find the loop entrance point
        slow = 0
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
            
        return slow
        #Phase 1: Finding the Collision (slow = 0, fast = 0)
        #Turn 1:
	    #slow moves 1 step: 0 → 2 (nums[0] = 2)
	    #fast moves 2 steps: 0 → 2 → 1 (nums[nums[0]] = 1)
        #Turn 2:
	    #slow moves 1 step: 2 → 1 (nums[2] = 1)
	    #fast moves 2 steps: 1 → 3 → 1 (nums[nums[1]] = 1)
        #slow == fast == 1 Because fast was moving twice as fast, it looped around 1 → 3 → 1 and met slow at 1.

        

         
        