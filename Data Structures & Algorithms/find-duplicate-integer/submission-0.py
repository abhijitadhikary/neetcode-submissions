class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        it1 = nums[0]
        it2 = nums[nums[0]]

        while True:
            if it1 == it2:
                break
            it1 = nums[it1]
            it2 = nums[nums[it2]]
        
        c = it1

        it1 = c
        it2 = 0

        while True:
            if it1 == it2:
                break
            it2 = nums[it2] 
            it1 = nums[it1]
        
        return it1