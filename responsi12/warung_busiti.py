def count(coins, sum):
    n = len(coins)

    dp = [0] * (sum +1)
    dp[0] = 1
    
    for i in sum:
        for j in coins(i-1):
            dp[j] += dp[j] + dp[j - sum]