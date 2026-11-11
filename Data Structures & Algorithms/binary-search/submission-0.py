'''
Umpire:

understand:
input: Te array of numbers bbut they aaer distinct
output: give the index of the target
egdege cases: what if it eampy, what happen if th number is not there
recmonaded time is o(logn)
'''


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        


        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                right = mid -1
            elif nums[mid] < target:
                left = mid + 1
        return  - 1

        