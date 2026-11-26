
def compareTriplets(a, b):
    alice = 0
    bob = 0

    for i in range(3):
        if a[i] > b[i]:
            alice += 1
        elif a[i] < b[i]:
            bob += 1

    return [alice, bob]


if __name__ == '__main__':
    a = list(map(int, input("Enter Alice's scores: ").split()))

    b = list(map(int, input("Enter Bob's scores: ").split()))

    result = compareTriplets(a, b)

    print("Result:", *result)
