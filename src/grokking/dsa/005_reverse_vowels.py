class Solution_005:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def reverseVowels(self,s):
        characters = list(s)
        vowel_index = []
        for i in range(0, len(characters)):
            if characters[i] == 'a' or characters[i] == 'e' or characters[i] =='i' or characters[i] == 'o' or characters[i] == 'u' or characters[i] == 'A' or characters[i] == 'E' or characters[i] =='I' or characters[i] == 'O' or characters[i] == 'U':
                vowel_index.append(i)

        i = 0
        j = len(vowel_index)-1
        while i < j:
            temp = characters[vowel_index[i]]
            characters[vowel_index[i]] = characters[vowel_index[j]]
            characters[vowel_index[j]] = temp
            i+=1
            j-=1

        return "".join(characters)

if __name__ == '__main__':
    s5 = Solution_005()
    print(s5.reverseVowels('programming'))

