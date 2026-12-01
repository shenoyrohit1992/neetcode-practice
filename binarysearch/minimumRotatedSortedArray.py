class Solution:
    def findMinRotatedSortedArray(nums: List[int]) -> int:

        l, r = 0, len(nums) - 1
        minimum = nums[0]

        while l <= r:
            # if at any point l to r is sorted, then compare current min to nums[l] and end
            if nums[l] < nums[r]:
                minimum = min(minimum, nums[l])
                break

            mid = (l + r) // 2
            # check if left to mid is sorted (then search right)
            # or right to mid is sorted (then search left)
            minimum = min(minimum, nums[mid])

            if nums[mid] >= nums[l]:
                l = mid + 1
            else:
                r = mid - 1
        return minimum
