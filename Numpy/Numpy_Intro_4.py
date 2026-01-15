
# Numpy : Numerical Python
# Numpy is a python library for working with arrays
# it has function for working on domain of liner , algebra , matrices
# It is an open source library created by Travis Oliphant in the year 2005

import numpy as np

def main():

    arr0 = np.array(11)
    print(arr0.ndim)

    arr = np.array([1,2,3,4,5])
    print(arr[3])

    arr2 = np.array([[1,2],[2,3]])
    print(arr2[0,1])

    arr3 = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[4,5,6]]])

    print(arr3)               
    print(arr3[0,1,2])


if __name__ == "__main__":
    main()
    lis = [1,2,3,4,5,6,7,8,9]
    print(lis[-1])


