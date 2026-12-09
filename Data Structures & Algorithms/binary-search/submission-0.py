class Solution:
    def search(self, nums: List[int], target: int) -> int:
        seen={}
        for i,n in enumerate(nums):
            if target==n:
                return i
            seen[n]=i
        return -1