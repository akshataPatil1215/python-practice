# Defining function, list arr and number target
def two_sum(arr, target):

    # Stores the lenght of the array list
    n = len(arr)

    # This picks the first number of the pair
    for i in range(n):

        #This picks the second number
        for j in range (i+1, n):

            #Adds two choosen numbers and checks whether the sum equals the target
            if arr[i] + arr[j] == target:

                #If it matches prints otherwise returns
                print([i, j])
                return
#Main Function
def main():
    
    #Taking input for the size in the array
    n = int(input())

    #Taking input for the target sum
    target = int(input())

    #Takinhg input for the elements in the array
    element = input().split()

    #converting string elements into integer and storing in list
    arr= [int(el) for el in element]
    two_sum(arr, target)

if __name__ == "__main__":
    main()