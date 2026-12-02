"""LeetCode 22: Generate Parentheses."""


class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        """Generate every valid combination of n pairs using backtracking.

        Add a left parenthesis while fewer than n have been used; add a right
        parenthesis only when it will not outnumber the left parentheses.
        There are C_n results (the nth Catalan number); constructing them takes
        O(n * C_n) time and O(n) working space, excluding the returned output.
        """
        if n < 0:
            raise ValueError("n must be non-negative")

        result: list[str] = []
        path: list[str] = []

        def backtrack(left: int, right: int) -> None:
            if left == n and right == n:
                result.append("".join(path))
                return
            if left < n:
                path.append("(")
                backtrack(left + 1, right)
                path.pop()
            if right < left:
                path.append(")")
                backtrack(left, right + 1)
                path.pop()

        backtrack(0, 0)
        return result


if __name__ == "__main__":
    solution = Solution()
    assert solution.generateParenthesis(1) == ["()"]
    assert set(solution.generateParenthesis(3)) == {
        "((()))", "(()())", "(())()", "()(())", "()()()"
    }
    assert solution.generateParenthesis(0) == [""]
    print(solution.generateParenthesis(3))
