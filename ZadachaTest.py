def minimum_path_sum(triangle):
    if not triangle or not triangle[0]:
        return 0

    n = len(triangle)

    dp = triangle[-1][:]

    for i in range(n - 2, -1, -1):
        for j in range(len(triangle[i])):
            dp[j] = triangle[i][j] + min(dp[j], dp[j + 1])

    return dp[0]


if __name__ == "__main__":
    # Пример 1
    triangle1 = [
        [2],
        [3, 4],
        [6, 5, 7],
        [4, 1, 8, 3]
    ]
    result1 = minimum_path_sum(triangle1)
    print(f"Треугольник 1: {result1}")

    # Пример 2
    triangle2 = [
        [-1],
        [2, 3],
        [1, -1, -3],
        [4, 2, 1, 3]
    ]
    result2 = minimum_path_sum(triangle2)
    print(f"Треугольник 2: {result2}")