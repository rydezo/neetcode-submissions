class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # make set for easy look-ups of nums
        numSet = set(nums)

        longestSeq = 0

        for num in nums:
            # check if start of seq
            if num-1 not in numSet:
                length = 0
                while (num+length) in numSet:
                    length += 1
                longestSeq = max(longestSeq, length)

        return longestSeq