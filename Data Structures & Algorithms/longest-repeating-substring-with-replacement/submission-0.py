class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        right = 0
        max_count = 0
        freq = {}

        while right < len(s):
            freq[s[right]] = freq.get(s[right], 0) + 1

            max_freq = max(freq.values())
            count = right - left + 1

            if count - max_freq > k:
                freq[s[left]] -= 1
                left += 1

            max_count = max(max_count, right - left + 1)
            right += 1

        return max_count