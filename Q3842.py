class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        a=['off']*101
        ans=[]
        bulbs.sort()
        for i in range(len(bulbs)):
            if a[bulbs[i]]=='off':
                a[bulbs[i]]='on'
                ans.append(bulbs[i])
            else:
                a[bulbs[i]]='off'
                ans.remove(bulbs[i])
        return sorted(ans)
        


        
