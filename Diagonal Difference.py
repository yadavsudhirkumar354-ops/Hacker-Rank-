
import math
import os
import random
import re
import sys

def diagonalDifference(arr):
    n = len(arr)

    leftDiagonal = 0
    rightDiagonal = 0

    for i in range(n):
        leftDiagonal += arr[i][i]
        rightDiagonal += arr[i][n - 1 - i]

    return abs(leftDiagonal - rightDiagonal)


if __name__ == '__main__':
    n = int(input().strip())

    arr = []

    for _ in range(n):
        arr.append(list(map(int, input().rstrip().split())))

    result = diagonalDifference(arr)

    print(result)
