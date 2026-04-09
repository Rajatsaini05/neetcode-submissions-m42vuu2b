class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {}
        final = []
        for key, value in enumerate(nums):
            result = target - value
            if result in hashMap:
                final.append(hashMap.get(result)) 
                final.append(key) 
                return final
            hashMap[value] = key
        