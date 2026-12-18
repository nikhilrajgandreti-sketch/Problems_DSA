# Three approaches to move zeros in an array to the end while maintaining the order of non-zero elements.
# in the order of time complexity from O(n^2) to O(n).
def zeros_quadretic(data:list)->list:
    """O(n^2) time, O(1) extra space.
    Swap each zero with the first non-zero to its right."""
    temp = data[:]
    n = len(temp)
    i = 0
    while i <n:
        if temp[i] == 0:
            j = i + 1
            while j <n:
                if temp[j] !=0:
                    temp[i],temp[j] = temp[j],temp[i]
                    break
                j += 1
        i += 1
    return temp 


def zeros_sort(data: list) -> list:
    """O(n log n) time.
    Python's sort is stable, so sorting by "is it zero?" pushes zeros
    to the end and leaves the non-zeros in their original order."""
    temp = data[:]
    temp.sort(key=lambda x: x == 0)
    return temp




def zeros_linear(data:list)->list:
    """O(n) time, O(1) extra space.
    Move non-zero elements to the front and fill the rest with zeros."""
    temp = data[:]
    n = len(temp)
    i = 0
    j = 0
    while i <n:
        if temp[i] != 0:
            temp[j], temp[i] = temp[i], temp[j]
            j += 1
        i += 1
    return temp
