class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        temp = {}
        for i in range(len(nums)):
            num = nums[i]
            if num in temp:
                return [temp[num], i]
            req_num = target - num
            temp[req_num] = i
        