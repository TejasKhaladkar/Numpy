
# Copy Vs View In Numpy

import numpy as np

#Slicing :

def main():
    arr = np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15])

    print(arr.shape)
    print(arr)
    print()

    newarr = arr.reshape(3.5)
    print(newarr.shape)
    print()
    print(newarr)
    print()

    print()
    newarr1 = arr.reshape(1,3,5)
    print(newarr1.shape)
    print()
    print(newarr1)
    print()
    
    arr1 = newarr1.reshape(-1)
    print(arr1.shape)
    print()
    print(arr1)
    print()

    arr2 = np.array([11,21,31])
    arr3 = np.array([411,51,61])

    arr4 = np.concatenate((arr2,arr3))
    print(arr4)

if __name__ == "__main__":
    main()
    

