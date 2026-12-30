import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # find the min and max possible eating speed
        # initialize left which will always start from 1 and right where right is max(number of bananas
        # in the pile)

        left = 1
        right = max(piles)

        while left <= right:
            mid = (left+right) // 2
            
            hours = 0
            # calculate the running total of hours
            # by adding time required in every pile for
            # speed == mid
            for pile in piles:
                hours += math.ceil(pile / mid)

            # if hours > input h, then we move the left to mid + 1,
            # reducing search space from left
            if hours > h:
                left = mid + 1

            # mid is the minimal best candidate for result, but we will 
            # reduce right since its the max speed
            else:
                result = mid
                right = mid - 1

        return result
        
