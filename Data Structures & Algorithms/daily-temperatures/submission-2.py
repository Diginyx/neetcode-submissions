class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        mono_dec_stack = []
        res = [0] * len(temperatures)

        for i in range(len(temperatures)):
            while mono_dec_stack and temperatures[mono_dec_stack[-1]] < temperatures[i]:
                popped_val = mono_dec_stack.pop()
                res[popped_val] = i - popped_val 
            mono_dec_stack.append(i)
        
        return res