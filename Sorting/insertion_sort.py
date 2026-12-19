# insertion sort algorithm implementation
# sorting from the start

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key
    return arr

def main():
    arr = [29, 10, 14, 37]
    answer = insertion_sort(arr)
    print(answer)


if __name__ == "__main__":
    main()

# answer
# [10, 14, 29, 37]