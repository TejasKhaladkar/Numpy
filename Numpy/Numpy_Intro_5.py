
import numpy as np

#Slicing :
def main():
    arr = np.array([1,2,3,4,5])

    #Start from index 1 till end
    print(arr[1:]) # [2 3 4 5]

    #Start from beginning and till in index 3 (-1)
    print(arr[:3]) # [1 2 3 ]

    #Start from index 2 till index 4(-1)
    print(arr[2:4]) # [2 3 4 ]

    #Reverse Array
    print(arr[::-1])

    #Reverse word
    name = "malayalam"
    print(name[::-1])

if __name__ == "__main__":
    main()

