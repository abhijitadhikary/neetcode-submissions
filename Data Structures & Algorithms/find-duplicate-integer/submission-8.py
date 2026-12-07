class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = 0
        fast = nums[0]

        power = 1
        length = 1

        while slow != fast:
            if length == power:
                length = 0
                power *= 2
                slow = fast
            fast = nums[fast]
            length += 1

        slow = 0
        fast = 0

        for _ in range(length):
            fast = nums[fast]
        
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        
        return slow