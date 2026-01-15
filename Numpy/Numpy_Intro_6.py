
# Copy Vs View In Numpy

import numpy as np

#Slicing :

def main():
    arr = np.array([1,2,3,4,5])

    x = arr.copy()

    print(arr)
    print(x)

    x[0] = 42

    print(arr)
    print(x)


    ########## VIEW #########

    arr1 = np.array([4,5,6,7,8,9])

    y = arr1.view()

    print(arr1)
    print(y)

    y[0] = 42

    print(arr1)
    print(y)

if __name__ == "__main__":
    main()
    

