class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # strs = ["pots","tops"]
        anagramMap = defaultdict(list)

        for string in strs:
            anagramMap[tuple(sorted(string))] += [string]

        return list(anagramMap.values())