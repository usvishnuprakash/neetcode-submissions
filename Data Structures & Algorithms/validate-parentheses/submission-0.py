class Solution:
    def isValid(self, s: str) -> bool:
        values = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }

        seen =[]
        for each in s:
            if values.get(each):

                if seen and seen[-1] == values.get(each):
                    seen.pop()
                else:
                    return False
                
            else:
                seen.append(each)
            
        
        return len(seen) == 0


        