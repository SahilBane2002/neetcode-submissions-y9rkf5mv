class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        left = 0
        right = 1
        max_count = 1

        while right < len(s):
            # right = right + 1
            if s[right] in s[left:right]:
                left+=1
            else:
                count = right - left + 1
                max_count = max(max_count, count)
                right+=1

        return max_count