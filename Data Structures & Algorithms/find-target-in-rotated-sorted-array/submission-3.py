class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # initialize binary search
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            # Determine which half is sorted
            if nums[mid] == target:
                return mid
            elif nums[left] <= nums[mid]: # left half is sorted
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else: # right half is sorted
                # Check if target is within the right half
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1


        return -1