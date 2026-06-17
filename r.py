def rotate_array(arr,k):
    n = len(arr)
    k = k%n
    rotate = arr[-k:]+arr[:-k]
    return rotate
n = int(input("Enter the number of elements:"))
arr = []
for i in range(n):
    num = int(input("Enter element value:"))
    arr.append(num)
k = int(input("Enter k value:"))    
result = rotate_array(arr,k)  
print("array after rotation:",result)    