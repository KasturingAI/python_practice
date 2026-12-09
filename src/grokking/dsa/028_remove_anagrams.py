class Solution028:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def __get__ascii__arr(self, word):
        ascii_hash = [0 for _ in range(0, 26)]
        for w in word:
            ascii_val = ord(w) - 97
            ascii_hash[ascii_val] += 1
        res_word = []
        for i in range(0, 26):
            count= ascii_hash[i]
            while count > 0:
                res_word.append(chr(i+97))
                count-=1
        return "".join(res_word)


    def removeAnagrams(self,words):
        i=0
        res = []
        while i < len(words):
            j = i+1
            res.append(words[i])
            while j < len(words) and self.__get__ascii__arr(words[i]) == self.__get__ascii__arr(words[j]):
                j+=1
            i=j
        return res

if __name__ == '__main__':
    s28 = Solution028()
    print(s28.removeAnagrams(["code","doce","ecod","fizz","buzz","zzub"]))
    print(s28.removeAnagrams(["hello"]))
    print(s28.removeAnagrams(["apple","banana","cherry"]))
    print(s28.removeAnagrams(["cat","act","dog","god","cat","tac"]))
    print(s28.removeAnagrams(["x","x","y","y","z","z","x"]))