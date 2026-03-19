def bubbleSort(A):
    """Bubble sort algorithm."""
    n = len(A)
    for i in range(n):
        for j in range(0, n-i-1):
            if A[j] > A[j+1]:
                A[j], A[j+1] = A[j+1], A[j]

def insertionSort(A):
    """Insertion sort algorithm."""
    for i in range(1, len(A)):
        key = A[i]
        j = i - 1
        while j >= 0 and key < A[j]:
            A[j + 1] = A[j]
            j -= 1
        A[j + 1] = key

def selectionSort(A):
    """Selection sort algorithm."""
    for i in range(len(A)):
        min_idx = i
        for j in range(i + 1, len(A)):
            if A[j] < A[min_idx]:
                min_idx = j
        A[i], A[min_idx] = A[min_idx], A[i]

def mergeSort(A):
    """Merge sort algorithm."""
    if len(A) > 1:
        mid = len(A) // 2
        left_half = A[:mid]
        right_half = A[mid:]

        mergeSort(left_half)
        mergeSort(right_half)

        i = j = k = 0

        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                A[k] = left_half[i]
                i += 1
            else:
                A[k] = right_half[j]
                j += 1
            k += 1

        while i < len(left_half):
            A[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            A[k] = right_half[j]
            j += 1
            k += 1

def quickSort(A):
    """Quick sort algorithm."""
    quickSortRecurse(A, 0, len(A) - 1)

def quickSortRecurse(A, leftIdx, rightIdx):
    if leftIdx < rightIdx:
        pivotIdx = doPartitioning(A, leftIdx, rightIdx)
        quickSortRecurse(A, leftIdx, pivotIdx - 1)
        quickSortRecurse(A, pivotIdx + 1, rightIdx)

def doPartitioning(A, leftIdx, rightIdx):
    pivot = A[rightIdx]
    i = leftIdx - 1
    for j in range(leftIdx, rightIdx):
        if A[j] <= pivot:
            i += 1
            A[i], A[j] = A[j], A[i]
    A[i + 1], A[rightIdx] = A[rightIdx], A[i + 1]
    return i + 1

