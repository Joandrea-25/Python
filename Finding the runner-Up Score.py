if __name__ == '__main__':
    n = int(input())
    arr = list(set(map(int, input().split())))

    # First loop: find the largest score
    largest = arr[0]
    for i in arr:
        if i > largest:
            largest = i

    # set() left only one copy, so this removes the largest completely
    arr.remove(largest)

    # Second loop: find the largest of the remaining scores
    runner_score = arr[0]
    for i in arr:
        if i > runner_score:
            runner_score = i

    print(runner_score)
