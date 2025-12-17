def moneydividebyrecursion(amount, denominations):
    if amount == 0:
        return 1
    if amount < 0 or not denominations:
        return 0
    include_first = moneydividebyrecursion(amount - denominations[0], denominations)
    exclude_first = moneydividebyrecursion(amount, denominations[1:])
    return include_first + exclude_first

print("enter the amount:")
amount = int(input())
print("enter the denominations (space-separated):")
denominations = list(map(int, input().split()))
print("Number of ways to make change:", end=" ")
print(moneydividebyrecursion(amount, denominations))