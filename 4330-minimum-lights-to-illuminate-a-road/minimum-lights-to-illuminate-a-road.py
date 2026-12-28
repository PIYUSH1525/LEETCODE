class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        stack = []
        unlit = -1
        for i in range(n):
            if not lights[i] and i > unlit:
                stack.append(i)
                continue
            while stack and stack[-1] >= i - lights[i]:
                stack.pop()
            unlit = max(unlit, i + lights[i])
        result = 0
        while stack:
            result += 1
            curr = stack.pop()
            if stack and stack[-1] + 1 == curr:
                curr = stack.pop()
            if stack and stack[-1] + 1 == curr:
                stack.pop()
        return result