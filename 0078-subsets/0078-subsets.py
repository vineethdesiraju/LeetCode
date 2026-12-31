class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        op=[]
        res=[]
        n=len(nums)
        def all_subsets(i):  #kept it inside subsets function to directly access nums op res n rather than giving parameters
            if i==n:
                res.append(op.copy()) #if we wont append copy, res will have all empty lists coz thats what remains in op at the end
                #Same Memory Address: When you do res.append(op), Python doesn't take a snapshot of what is inside op at that moment. Instead, it puts a pointer directly to the single op list in memory. Every slot in res ends up pointing to that exact same list.
                return
            op.append(nums[i])
            all_subsets(i+1)
            op.pop()
            all_subsets(i+1) 
        all_subsets(0)
        return res
        