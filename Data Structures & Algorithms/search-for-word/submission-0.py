class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # res = []
        b_len_m,b_len_n,w_len = len(board),len(board[0]),len(word)
        def dfs(m,n,index_):
            if index_ == w_len:
                return True
            if (m<0 or n<0 or m>=b_len_m or n>=b_len_n or
                board[m][n]!=word[index_]):
                return False
            temp = board[m][n]
            board[m][n] = '#'
            found = (
                dfs(m+1,n,index_+1) or 
                dfs(m-1,n,index_+1) or
                dfs(m,n+1,index_+1) or
                dfs(m,n-1,index_+1)
            )
            board[m][n] = temp
            return found
        for i in range(b_len_m):
            for j in range(b_len_n):
                if board[i][j] == word[0]:
                    if dfs(i,j,0):
                        return True
        return False