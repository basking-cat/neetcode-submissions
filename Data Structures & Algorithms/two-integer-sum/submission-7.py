class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            hashmap[nums[i]] = i

        for i in range(len(nums)):
            rest = target - nums[i]
            if rest in hashmap and i < hashmap[rest]:
                return [i, hashmap[rest]]