class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = [[p,s] for p, s in zip(position, speed)]
        fleet=0
        cur_max_time=0.0
        for p, s in sorted(pair)[::-1]:
            tta=((target-p)/s)
            if tta>cur_max_time:
                fleet +=1
                cur_max_time=tta
        return fleet
           