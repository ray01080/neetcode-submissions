class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        def dfs(subset,left,right):
            if left==right==n:
                res.append(subset)
                return
            if left<n:
                dfs(subset+'(',left+1,right)
            if left>right:
                dfs(subset+')',left,right+1)
        dfs("",0,0)
        return res