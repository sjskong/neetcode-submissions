class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = dict()
        for i in range(len(nums)):
            if (ind := d.get(nums[i])) is not None:
                return sorted([i, ind])
            else:
                d[target-nums[i]] = i


