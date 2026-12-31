class Solution:
    def isPalindrome(self, s: str) -> bool:
        shortenedString = ""
        for char in s:
            if char.isalnum():
                shortenedString += char.lower()

        return shortenedString == shortenedString[::-1]