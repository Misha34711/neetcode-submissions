class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
        lo=0
        ro=0
        ho=m-1
        while(lo<=ho):
            mid=(lo+ho)//2
            if matrix[mid][0]==target:
                return True
            elif matrix[mid][0]<target:
                ro=max(mid,ro)
                lo=mid+1
            else:
                ho=mid-1
        l=0
        h=n-1

        while(l<=h):
            mid=(l+h)//2
            if matrix[ro][mid]==target:
                return True
            elif matrix[ro][mid]>target:
                h=mid-1
            else:
                l=mid+1
        return False

        