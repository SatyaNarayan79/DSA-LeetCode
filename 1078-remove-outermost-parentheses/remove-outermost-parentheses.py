class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        result=""
        count=0
        for cha in s:
            if cha == '(':
                count+=1
                if count > 1:
                    result += cha
            else:
                count -= 1 
                if count > 0:
                    result += cha
        return result                   