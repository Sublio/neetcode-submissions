class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vovels = "aeiou"
        ans = []
        for q in queries:
            left , right = q[0], q[1]
            cur_res = 0
            for i in range(left, right+1):
                cur_word = words[i]
                start_char, end_char = words[i][0], words[i][-1]
                if start_char in vovels and end_char in vovels:
                    cur_res +=1
            ans.append(cur_res)

        return ans
        