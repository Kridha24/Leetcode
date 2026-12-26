class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        
        initial = [0] * 101 
        result = []
        
        for i in bulbs:
            if initial[i] == 0:
                initial[i] = 1
            else:
                initial[i] = 0

        for i in range(1, 101):
            if initial[i] == 1:
                result.append(i)
        return result    


                             


