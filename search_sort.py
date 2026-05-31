def get_student_ids():
    student_ids = []

    n = int(input("Enter number of student IDs: "))

    for i in range(n):
        id_val = int(input(f"Enter ID {i+1}: "))
        student_ids.append(id_val)

    return student_ids


def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def run_search_sort():
    print("\n=== Sorting and Searching Student IDs ===")

    student_ids = get_student_ids()
    print("\nOriginal IDs:", student_ids)

    bubble_sorted = bubble_sort(student_ids.copy())
    print("Sorted IDs (Bubble Sort):", bubble_sorted)

    selection_sorted = selection_sort(student_ids.copy())
    print("Sorted IDs (Selection Sort):", selection_sorted)

    target = int(input("\nEnter ID to search: "))

    lin_index = linear_search(bubble_sorted, target)
    if lin_index != -1:
        print("Linear Search: ID found at index", lin_index)
    else:
        print("Linear Search: ID not found")

    bin_index = binary_search(bubble_sorted, target)
    if bin_index != -1:
        print("Binary Search: ID found at index", bin_index)
    else:
        print("Binary Search: ID not found")