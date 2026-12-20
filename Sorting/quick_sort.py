#quick sort implementation

def partionindex(arr,l,r):
    pivot = arr[l]
    i = l
    j = r

    while(i < j):

        while(arr[i] <= pivot and i < r):
            i += 1

        while(arr[j] > pivot and j > l):
            j -= 1

        if i < j :
            arr[i],arr[j]  = arr[j],arr[i]

    arr[l],arr[j] = arr[j],arr[l]
    return j
    



def quicksort(arr,l,r):
    if l < r:
        pi = partionindex(arr,l,r)
        quicksort(arr,l,pi-1)
        quicksort(arr,pi+1,r)


def main():
    arr = [ 23,1,5,8,9]
    l = 0
    r = len(arr) - 1

    quicksort(arr,l,r)
    print(arr)


if __name__ == "__main__":
    main()