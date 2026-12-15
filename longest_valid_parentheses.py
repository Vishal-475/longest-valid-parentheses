def longestValidParentheses(s):
    stack = [-1]
    max_len = 0

    for i in range(len(s)):
        if s[i] == '(':
            stack.append(i)
        else:
            stack.pop()
            if len(stack) == 0:
                stack.append(i)
            else:
                max_len = max(max_len, i - stack[-1])

    return max_len


if __name__ == "__main__":
    s = input("Enter parentheses string: ").strip()
    print(longestValidParentheses(s))
