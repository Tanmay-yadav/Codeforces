# This function solves ONE test case
def solve():

    # Read the size of the arrays
    # Example input: 4
    n = int(input())

    # Read array a
    # Example input: 2 3 6 7
    # input() -> "2 3 6 7"
    # .split() -> ["2", "3", "6", "7"]
    # map(int, ...) -> 2, 3, 6, 7
    # list(...) -> [2, 3, 6, 7]
    a = list(map(int, input().split()))

    # Read array b
    # Example input: 1 4 5 8
    b = list(map(int, input().split()))

    # Stores sum of larger values from each pair
    total = 0

    # Stores the largest "minimum" value among all pairs
    best = 0

    # zip(a, b) pairs corresponding elements
    #
    # a = [2, 3, 6, 7]
    # b = [1, 4, 5, 8]
    #
    # zip(a,b) produces:
    # (2,1)
    # (3,4)
    # (6,5)
    # (7,8)
    #
    for x, y in zip(a, b):

        # Add the larger element of the pair
        #
        # Pair (2,1) -> add 2
        # Pair (3,4) -> add 4
        # Pair (6,5) -> add 6
        # Pair (7,8) -> add 8
        #
        total += max(x, y)

        # Find the largest value among all pair minimums
        #
        # Pair (2,1) -> min = 1
        # Pair (3,4) -> min = 3
        # Pair (6,5) -> min = 5
        # Pair (7,8) -> min = 7
        #
        # Largest minimum = 7
        #
        best = max(best, min(x, y))

    # Final answer
    #
    # total = 2 + 4 + 6 + 8 = 20
    # best = 7
    #
    # answer = 20 + 7 = 27
    print(total + best)


# Number of test cases
# Example input:
# 3
t = int(input())

# Run solve() t times
#
# If t = 3:
# solve()  # test case 1
# solve()  # test case 2
# solve()  # test case 3
#
# '_' means we don't need the loop variable
for _ in range(t):
    solve()


    # 