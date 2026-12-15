# selection sort algorithm implementation 
# sorting from the start

def selection_sort(arr):
    for i in range(len(arr)-1):
        mini_index = i

        for j in range(i+1,len(arr)):
            if arr[j] < arr[mini_index]:
                mini_index = j

        arr[i], arr[mini_index] = arr[mini_index], arr[i]
    return arr
        

def main():
    arr = [ 29,10,14,37]  
    answer = selection_sort(arr)
    print(answer)
    
if __name__ == "__main__":
    main()

# answer
# [10, 14, 29, 37]
    