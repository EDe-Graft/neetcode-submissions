class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramMap = defaultdict(list)
        charCount = [0] * 26

        for string in strs:
            for char in string:
                charCount[ord(char) - 97] = charCount[ord(char) - 97] + 1
            anagramMap[tuple(charCount)] += [string]
            charCount = [0] * 26

        
        return list(anagramMap.values())
