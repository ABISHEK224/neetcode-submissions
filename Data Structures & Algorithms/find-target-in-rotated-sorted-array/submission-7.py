class Solution:
    def search(self, a: List[int], target: int) -> int:
        left,right = 0,len(a)-1

        while left<=right:
            mid = (left+right)//2
            print("mid",mid)

            if target == a[mid]:
                return mid

            elif a[left] <= a[mid]:
                if a[left]<= target < a[mid]:
                    right = mid-1
                else:
                    left=mid+1
                    print("here",left)
            else:
                if a[mid]<target<=a[right]:
                    left=mid+1
                else:
                    right=mid-1
        return -1
                

        