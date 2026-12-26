class Solution:

    def encode(self, strs: List[str]) -> str:
        joined = ""
        for s in strs:
            joined = f"{joined}{len(s)}#{s}"
        return joined
            


    def decode(self, s: str) -> List[str]:
        strings = []
        while True:
            if len(s) == 0:
                break
            #get length of string
            len_delimeter = 0
            for c in s:
                if c == "#":
                    break
                len_delimeter += 1
            # skip via length of string + len of # 
            # subtract 1 for index, but len_delimeter means there is n char for the length of the string
            print(len_delimeter)
            print((s[:0]))
            skip_len = int(s[:len_delimeter]) + len_delimeter + 1
            if s[0] == "0":
                strings.append("")
                s = s[len_delimeter + 1:]
                continue
            #skip by length of string
            strings.append(s[len_delimeter + 1: skip_len])
            s = s[skip_len:]
        return strings