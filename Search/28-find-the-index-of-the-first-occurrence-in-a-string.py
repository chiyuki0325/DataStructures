class Solution:
    def strStr_naive(self, haystack: str, needle: str) -> int:
        # 就嗯暴力也不是不能过对吧。
        i = j = 0
        m = len(haystack)
        n = len(needle)
        while i<m:
            while haystack[i+j] == needle[j]:
                j+=1
                if j==n:
                    return i
                if i+j==m:
                    return -1
            j=0
            i+=1
            if i==m:
                return -1
        return -1


    def strStr(self, haystack: str, needle: str) -> int:
        # 谁叫大二的期末考试开始考 KMP 了呢
        def _print(l: list):
            for el in l:
                print(el, end=" ")
            print()

        def build_next() -> list[str]:
            # _print(list(needle))
            _next = [0]
            pfx = 0
            pos = 1
            n = len(needle)
            while pos < n:
                while pfx > 0 and needle[pfx] != needle[pos]:
                    pfx = _next[pfx-1]  # 查上一位的公共前缀长度
                if needle[pfx] == needle[pos]:
                    pfx += 1
                _next.append(pfx)
                pos += 1
                # _print(_next)
            return _next

        _next = build_next()

        i = j = 0
        m = len(haystack)
        n = len(needle)
        # print("========== CASE", haystack, needle)
        # _print(needle)
        # _print(_next)
        while i<m:
            # print(i)
            while haystack[i+j] == needle[j]:
                # print(haystack[i:i+j+1], needle[:j+1], "match")
                j+=1
                if j==n:
                    return i
                if i+j==m:
                    return -1
            # print(haystack[i:i+j+1], needle[:j+1], "NOT MATCH")
            if j > 0:
                shift_j=_next[j-1]
                i += j - shift_j
                # print("j", j, "shifted to", shift_j)
                j = shift_j
            else:
                i+=1
            if i==m:
                return -1
        return -1


if __name__=="__main__":
    s=Solution()
    assert s.strStr("ABABABABCA", "ABABCA")==4
    assert s.strStr("sadbutsad", "sad")==0
    assert s.strStr("leetcode", "leeto")==-1
    assert s.strStr("mississippi","issipi")==-1
    assert s.strStr("hello", "ll")==2
