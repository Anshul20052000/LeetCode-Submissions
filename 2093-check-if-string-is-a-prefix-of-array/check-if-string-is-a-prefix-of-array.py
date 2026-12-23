class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        # dummy_s = ''
        prefix = ''
        for ele in words:
            # dummy_s += ele
            # if dummy_s in s and len(s) == len(dummy_s):
            #     return True
            # elif len(dummy_s) > len(s) or dummy_s not in s:
            #     return False       
            prefix += ele
            if prefix == s:
                return True
            if len(prefix)>len(s):
                return False         
        return False