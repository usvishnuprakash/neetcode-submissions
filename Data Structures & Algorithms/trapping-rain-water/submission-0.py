class Solution:
    def trap(self, height: List[int]) -> int:

        left = 0
        right = len(height) -1


        left_max = 0
        right_max = 0

        total_water = 0
        while left < right:
            left_max= max(left_max,height[left] )
            right_max = max(right_max,height[right])

            current_min = min(left_max,right_max) 

            

            if height[left] < height[right]:
                total_water += current_min - height[left]
                left +=1
                
            else:
                 total_water += current_min - height[right]
                 right -=1
                 
        
        return total_water



        