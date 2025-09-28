class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        m = len(nums1)
        n = len(nums2)
        i,j=0,0
        result=[]
        while(i<m and j<n):
            if nums1[i] < nums2[j]:
                result.append(nums1[i])
                i+=1
            else:
                result.append(nums2[j])
                j+=1
        
        if i<m:
                result.extend(nums1[i:])
        if j<n:
                result.extend(nums2[j:])
        
        remainder = (m+n) % 2
        mid = (m+n) // 2
        print("mid" , mid)
        print(r"result",result)
        if remainder == 0:
            return (result[mid-1] + result[mid])/2.0
        else:
            return result[mid]

if __name__ == "__main__":
    sol = Solution()
    sol.findMedianSortedArrays([1,3],[2])
