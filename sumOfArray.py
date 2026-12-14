def two_sum(arr, target):
    n = len(arr)
    for i in range(n):
        for j in range (i+1, n):
            if arr[i] + arr[j] == target:
                print([i, j])
                return
def main():
    n = int(input())
    target = int(input())
    element = input().split()
    arr= [int(el) for el in element]
    two_sum(arr, target)

if __name__ == "__main__":
    main()