def frog(n):
    if n == 1:
        return 1
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        if i - 1 >= 1: dp[i] += dp[i - 1]
        if i - 2 >= 1: dp[i] += dp[i - 2]
        if i - 3 >= 1: dp[i] += dp[i - 3]
    return dp[n]

def min_path(matrix):
    m = len(matrix)
    n = len(matrix[0])
    dp = [[0] * n for _ in range(m)]
    dp[0][0] = matrix[0][0]
    for j in range(1, n):
        dp[0][j] = dp[0][j - 1] + matrix[0][j]
    for i in range(1, m):
        dp[i][0] = dp[i - 1][0] + matrix[i][0]
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = min(dp[i - 1][j], dp[i][j - 1]) + matrix[i][j]
    return dp[m - 1][n - 1]

def coins_count(coins, s):
    dp = [-1] * (s + 1)
    dp[0] = 0
    for i in range(1, s + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] != -1:
                if dp[i] == -1:
                    dp[i] = dp[i - coin] + 1
                else:
                    dp[i] = min(dp[i], dp[i - coin] + 1)
    return dp[s]

def increasing_line(arr):
    n = len(arr)
    if n == 0:
        return 0
    dp = [1] * n
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)

def backpack(weights, values, full_weight):
    n = len(weights)
    dp = [[0] * (full_weight + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w = weights[i - 1]
        v = values[i - 1]
        for cap in range(full_weight + 1):
            dp[i][cap] = dp[i - 1][cap]
            if w <= cap:
                dp[i][cap] = max(dp[i][cap], dp[i - 1][cap - w] + v)

    return dp[n][full_weight]

print("Задача 1")
print(f"при n = 10: {frog(10)}")

print("\nЗадача 2")
m = [
    [1, 3, 1],
    [1, 5, 1],
    [4, 2, 1]
]
print(f"Матрица {m}")
print(f"Минимальная сумма = {min_path(m)}")

print("\nЗадача 3")
print(f"Для монет [1, 10, 50] при сумме 90 нужно {coins_count([1, 10, 50], 90)} монет")
print(f"Для монет [13, 4, 9] при сумме 45 нужно {coins_count([13, 4, 9], 45)} монет")
print(f"Для монет [1, 35, 80] при сумме 94 нужно {coins_count([1, 10, 50], 94)} монет")

print("\nЗадача 4")
arr1 = [10, 9, 4, 11, 3, 49, 101, 18]
arr2 = [3, 1, 43, 4, 84, 9, 32, 6]
print(f"При массиве {arr1} длина НВП = {increasing_line(arr1)}")
print(f"При массиве {arr2} длина НВП = {increasing_line(arr2)}")

print("\nЗадача 5")
weights = [2, 3, 4, 5]
values  = [3, 4, 5, 6]
print(f"Веса: {weights}")
print(f"Стоимости: {values}")
print(f"Вместимость рюкзака: 8")
print(f"Максимальная ценность: {backpack(weights, values, 8)}")