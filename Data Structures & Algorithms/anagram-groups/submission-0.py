class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped_anagrams = {}
        for str in strs:
            sorted_str = "".join(sorted(str))
            if sorted_str in grouped_anagrams:
                grouped_anagrams[sorted_str].append(str)
            else:
                grouped_anagrams[sorted_str] = [str]
        return list(grouped_anagrams.values())
    


            