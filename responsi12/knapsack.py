N, W = map(int, input().split())

def knapsack(W, val, wt):
    dp = [0] * (W +1)

    for i in range(1, W+1):
        for j in range(wt[i - 1]):
            dp[j]+= max(dp[j], dp[j - wt[i - 1] -1] + val[i-1])
        return W
    
    print(knapsack(W, val, wt))
