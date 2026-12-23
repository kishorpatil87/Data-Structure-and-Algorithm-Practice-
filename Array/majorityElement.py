def majorityElement(v):
    if not v:
        return -1

    counts = {}
    for value in v:
        counts[value] = counts.get(value, 0) + 1

    max_count = max(counts.values())
    for value in v:
        if counts[value] == max_count:
            return value


def main():
    arr = [2, 2, 1, 1, 1,1, 2]
    ans = majorityElement(arr)
    print(ans)


if __name__ == "__main__":
    main()
    