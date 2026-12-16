
def climb_stairs(n, memo=None):

    if memo is None:
        memo = {}

    # Base cases
    if n <= 2:
        return n

    # Check whether answer is already stored
    if n in memo:
        return memo[n]

    # Calculate and store the answer
    memo[n] = climb_stairs(n - 1, memo) + climb_stairs(n - 2, memo)

    return memo[n]


print(climb_stairs(2))
print(climb_stairs(3))
print(climb_stairs(5))
