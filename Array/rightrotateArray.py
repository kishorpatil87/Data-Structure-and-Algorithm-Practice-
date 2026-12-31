


def reverseArray(arr,left,right):

    l = left
    r = right

    while l < r:
        arr[l],arr[r] = arr[r],arr[l]
        l += 1
        r -= 1


def rightRotateArray(arr,k):
    if not arr:
        return
    
    k = k % len(arr)
    
    if k == 0:
        return

    reverseArray(arr,0,len(arr)-1)
    reverseArray(arr,0,k-1)
    reverseArray(arr,k,len(arr)-1)


def main():
    arr = [23,4,12,2]
    k = 2
    rightRotateArray(arr,k)
    print(arr)


if __name__ == "__main__":
    main()