"""
Problem Statement
A traveling salesman needs to visit a set of N cities exactly once and return to the starting city. Given a distance matrix dist[i][j] representing the distance between city i and city j, find the minimum possible travel cost to visit all cities and return to the start.

Assume:

The graph is complete (a direct path exists between every pair of cities).

Distances are symmetric (dist[i][j] = dist[j][i]).

dist[i][i] = 0.

Input Format

First line: integer N (number of cities, 2 ≤ N ≤ 12).

Next N lines: each contains N integers, the distance matrix.

Output Format
Print a single integer: the minimum travel cost.
"""

def tsp_min_cost(dist):
    n = len(dist)
    # dp[mask][i] = min cost to visit all cities in 'mask', ending at city i
    # mask bit j = 1 if city j already visited
    INF = 10**9
    dp = [[INF] * n for _ in range(1 << n)]
    dp[1][0] = 0  # start at city 0, only city 0 visited

    for mask in range(1 << n):
        for i in range(n):
            if dp[mask][i] < INF:
                # try going to next unvisited city j
                for j in range(n):
                    if not (mask >> j) & 1:  # j not visited
                        new_mask = mask | (1 << j)
                        dp[new_mask][j] = min(dp[new_mask][j],
                                              dp[mask][i] + dist[i][j])

    # return to start city 0
    full_mask = (1 << n) - 1
    ans = min(dp[full_mask][i] + dist[i][0] for i in range(n))
    return ans

if __name__ == "__main__":
    n = int(input())
    dist = [list(map(int, input().split())) for _ in range(n)]
    print(tsp_min_cost(dist))