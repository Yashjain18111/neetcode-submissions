class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = defaultdict(int)
        for i in nums:
            result[i]= 1 + result[i]
        return sorted(result.keys(),key=result.get,reverse=True)[:k]




        
        