class Solution054:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def __combine__(self,matrix, row_index, col_index, formed_str, result):
        if row_index >= len(matrix):
            result.append("".join(formed_str))
            return
        curr_str = matrix[row_index]
        for i in range(0, len(curr_str)):
            formed_str[col_index] = curr_str[i]
            self.__combine__(matrix, row_index+1, col_index+1, formed_str, result)



    def letter_combinations(self,digits):
        if digits == '':
            return []
        enums = {"1":"","2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
        matrix = []
        for d in digits:
            if d  == '1':
                continue
            matrix.append(enums[d])
        result = []
        self.__combine__(matrix, 0, 0, ['' for _ in range(len(matrix))],result)
        return result

if __name__ == '__main__':
    s54 = Solution054()
    print(s54.letter_combinations('9'))
    print(s54.letter_combinations("73"))
    print(s54.letter_combinations("891"))
    print(s54.letter_combinations("8834"))