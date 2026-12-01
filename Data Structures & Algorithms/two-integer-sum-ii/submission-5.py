class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen={}
        for i, value in enumerate(numbers):
            look=target-value
            if look in seen:
                return [seen[look]+1, i+1]
            seen[value]=i
        return []
            

        