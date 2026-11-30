def bubble_sort(items):
    """Return a new list with the elements of items in ascending order.

    Uses bubble sort: repeated passes of adjacent compare-and-swap,
    stopping early once a full pass makes no swaps. The input list
    is not modified.
    """
    result = list(items)
    n = len(result)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result
