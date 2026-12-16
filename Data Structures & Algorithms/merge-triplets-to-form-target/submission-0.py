class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        good = set()

        for i in range(0,len(triplets)):
            t = triplets[i]
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue
            
            print([(i,v) for i,v in enumerate(t)])
            for i,v in enumerate(t):
                if v == target[i]:
                    good.add(i)

        return len(good) == len(target) 
            



            
        