class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        s=set(numbers)
        look=0
        for i in range(len(numbers)):
            look=target-numbers[i]
            if look in s:
                j=numbers.index(look)
                if i != j:
                    return sorted([i+1,j+1])
        return []
        