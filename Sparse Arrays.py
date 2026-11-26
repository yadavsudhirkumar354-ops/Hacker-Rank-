
def matchingStrings(stringList, queries):
    result = []

    for query in queries:
        count = stringList.count(query)
        result.append(count)

    return result


if __name__ == '__main__':
    n = int(input("Enter number of strings: "))

    stringList = []

    for i in range(n):
        stringList.append(input())

    q = int(input("Enter number of queries: "))

    queries = []

    for i in range(q):
        queries.append(input())

    result = matchingStrings(stringList, queries)

    print("Result:")
    for answer in result:
        print(answer)

