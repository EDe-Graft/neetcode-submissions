class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedString = ""
        for string in strs:
            encodedString += f'{len(string)}#{string}'
        return encodedString
        

    def decode(self, s: str) -> List[str]:
        decodedStrings, i = [], 0
        while i < len(s):
            #find end of prefix
            j = s.index("#", i)
            #find length of prefix, excluding "#" char
            prefixLen = int(s[i:j])
            #read chars based on prefix len
            decodedStrings.append(s[j+1: j+1+prefixLen])
            #move i pointer to next "#" char
            i = j + 1 + prefixLen
        return decodedStrings

