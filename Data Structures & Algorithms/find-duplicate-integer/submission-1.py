class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        head = 0
        slow = fast = head

        slow = nums[slow]
        fast = nums[fast]
        fast = nums[fast]

        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
            fast = nums[fast]

        slow2 = 0
        slow = nums[slow]
        slow2 = nums[slow2]

        while slow != slow2:
            slow = nums[slow]
            slow2 = nums[slow2]

        return slow