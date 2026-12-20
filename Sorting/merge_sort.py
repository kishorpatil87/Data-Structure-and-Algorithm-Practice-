#merge sort implementation


#merge function
def mergefunction(arr,mid,l,r):

    left = l 
    right = mid + 1
    newarr = []

    while left <= mid and right <= r:
        if arr[left]<=arr[right]:
            newarr.append(arr[left])
            left+=1
        else:
            newarr.append(arr[right])
            right+=1

    while left <= mid:
        newarr.append(arr[left])
        left += 1
    

    while right <= r:
        newarr.append(arr[right])
        right += 1

    arr[l:r + 1] = newarr
    

#sorting function
def mergesort(arr,l,r):

    if l >= r:
        return

    mid = (l + r)//2

    mergesort(arr,l,mid)
    mergesort(arr,mid + 1,r)
    mergefunction(arr,mid,l,r)

#main function
def main():
    arr =[ 5,2,9,22,3]
    l = 0
    r = len(arr)-1

    mergesort(arr,l,r)
    print(arr)


if __name__ == "__main__":
    main()