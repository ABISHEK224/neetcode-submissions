class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        hashMap = {}
        if len(hand) % groupSize !=0:
            return False
        for i in hand:
            hashMap[i] = hashMap.get(i,0)+1
    
        for i in sorted(hand):
            if hashMap[i] == 0:
                continue
            curr = 0
            j=i
            while curr < groupSize:
                if hashMap.get(j,0) <=0:
                    return False
                hashMap[j]-=1
                curr+=1
                j+=1
        return True












        