class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        max_freq = 0
        left = 0

        for right in range(len(s)):
            # Add current character to frequency map
            count[s[right]] = count.get(s[right], 0) + 1
            max_freq = max(max_freq, count[s[right]])

            # If replacements needed exceed k, shift the window rightward
            if (right - left + 1) - max_freq > k:
                count[s[left]] -= 1
                left += 1

        # The maximum window size achieved is (len(s) - left)
        return len(s) - left


# --- Test Cases ---
if __name__ == "__main__":
    sol = Solution()
    print(sol.characterReplacement("XYYX", 2))     # Output: 4
    print(sol.characterReplacement("AAABABB", 1))  # Output: 5