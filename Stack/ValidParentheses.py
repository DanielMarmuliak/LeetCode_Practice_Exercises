# Level: easy
class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack = []
        match_map = {")": "(", "}": "{", "]": "["}
        for c in s:
            if c not in match_map:
                stack.append(c)
            else:
                if not stack:
                    return False
                elif stack[-1] != match_map[c]:
                    return False
                stack.pop()
        if not stack:
            return True
        return False
