# bubble sort algorithm implementation 
# sorting from the end
def bubble_sort(arr):

    for i in range(len(arr)-1,1,-1):

        for j in range(i):
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]     
    return arr


def main():
    arr = [ 4,2,1,9,5]
    answer = bubble_sort(arr)
    print(answer)


if __name__ == "__main__":
    main()

#answer
[1, 2, 4, 5, 9]