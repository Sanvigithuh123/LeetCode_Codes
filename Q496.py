class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        a=[]
        for i in range(len(nums1)):
            j=0
            while (nums1[i]!=nums2[j]):
                j+=1
            else:
                flag=0
                for k in range(j+1,len(nums2)):
                    if nums1[i]<nums2[k]:
                        flag=1
                        a.append(nums2[k])
                        break
                if flag==0:
                    a.append(-1)
        return a
                

        
