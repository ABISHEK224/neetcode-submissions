class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        left ,right = 0,0

        result = []

        while left<len(firstList) and right<len(secondList):
            start1 = firstList[left][0]
            end1 = firstList[left][1]

            start2 = secondList[right][0]
            end2 = secondList[right][1]

            if start1 <= end2 and end1 >=start2:
                # print("inside intersec")
                result.append([max(start1,start2),min(end1,end2)])

            
            if end2 >= end1:
                left+=1
            else:
                right+=1
        return result 


        