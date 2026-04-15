class Solution:
    def findMedianSortedArrays(self, A, B):
        if len(A) > len(B):
            A, B = B, A
        m, n = len(A), len(B)
        l, r = 0, m
        
        while l <= r:
            i = (l + r) // 2
            j = (m + n + 1)//2 - i
            
            Aleft = float('-inf') if i == 0 else A[i-1]
            Aright = float('inf') if i == m else A[i]
            Bleft = float('-inf') if j == 0 else B[j-1]
            Bright = float('inf') if j == n else B[j]
            
            if Aleft <= Bright and Bleft <= Aright:
                if (m + n) % 2 == 0:
                    return (max(Aleft, Bleft) + min(Aright, Bright)) / 2
                return max(Aleft, Bleft)
            elif Aleft > Bright:
                r = i - 1
            else:
                l = i + 1