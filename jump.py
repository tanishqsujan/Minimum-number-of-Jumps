def min_jumps(num):
    n = len(num)
    dp = [float('inf')] * n
    dp[0] = 0
    
    for i in range(1, n):
        for j in range(i):
            if j + num[j] >= i:      #Check if it's possible to reach index i from index j
                dp[i] = min(dp[i], dp[j] + 1)
                
    return dp[n - 1]

num = [2, 3, 5, 3, 1, 6]
min_jump = min_jumps(num)
print("Minimum number of jumps needed:", min_jump)
