# Hoare's partition Scheme.

import random

def quicksort(arr, l, h):
    if(l < h):
        pivot_idx = part_random(arr, l, h)
        
        quicksort(arr , l , pivot_idx)
        quicksort(arr, pivot_idx + 1, h)


def part_random(arr , l, h):
    random_piv = random.randrange(l, h)

    arr[l], arr[random_piv] = arr[random_piv], arr[l]
    return partition(arr, l, h)


def partition(arr, l, h):
    pivot = l 
    i = l - 1
    j = h + 1
    while True:
        while True:
            i = i + 1
            if arr[i] >= arr[pivot]:
                break
        while True:
            j = j - 1
            if arr[j] <= arr[pivot]:
                break
        if i >= j:
            return j
        arr[i] , arr[j] = arr[j] , arr[i]

data = [4, 2, 9, 8, 0, 3, 1]
quicksort(data, 0, len(data) - 1)
print("Hasil sorting:", data)