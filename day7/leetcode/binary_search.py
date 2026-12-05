def main():

    print(search([5], 5)  )

def search(a, t) :

    left = 0
    right = len(a) -1
    while left <= right :
        mid = (left + right) // 2
        if a[mid] == t :
            return mid
        elif a[mid] > t:
            right = mid - 1
        else :
            left = mid + 1
    return -1

if __name__ == "__main__" :
    main()

