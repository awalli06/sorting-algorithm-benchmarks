"""
This file corresponds to the first graded lab of 2XC3.
Feel free to modify and/or add functions to this file.

In contains traditional implementations for:
1) Quick sort
2) Merge sort
3) Heap sort

Author: Vincent Maccio
"""
import random, time
import matplotlib.pyplot as plt
import math

random.seed(67)

# ************ Quick Sort ************
def quicksort(L):
    copy = quicksort_copy(L)
    for i in range(len(L)):
        L[i] = copy[i]


def quicksort_copy(L):
    if len(L) < 2:
        return L
    pivot = L[0]
    left, right = [], []
    for num in L[1:]:
        if num < pivot:
            left.append(num)
        else:
            right.append(num)
    return quicksort_copy(left) + [pivot] + quicksort_copy(right)

# *************************************


# ************ Merge Sort *************

def mergesort(L):
    if len(L) <= 1:
        return
    mid = len(L) // 2
    left, right = L[:mid], L[mid:]

    mergesort(left)
    mergesort(right)
    temp = merge(left, right)

    for i in range(len(temp)):
        L[i] = temp[i]


def merge(left, right):
    L = []
    i = j = 0

    while i < len(left) or j < len(right):
        if i >= len(left):
            L.append(right[j])
            j += 1
        elif j >= len(right):
            L.append(left[i])
            i += 1
        else:
            if left[i] <= right[j]:
                L.append(left[i])
                i += 1
            else:
                L.append(right[j])
                j += 1
    return L

# Bottom-Up Merge Sort for Experiment 7

def mergesort2(L):
    n = len(L)
    if n <= 1:
        return L
    
    size = 1

    while size < n:
        for i in  range (0, n, 2 * size):
            mid = min(i + size, n)
            end = min(i + 2 * size, n)

            Left = L[i:mid]
            Right = L[mid:end]

            merged = merge(Left, Right)

            for j in range(len(merged)):
                L[i + j] = merged[j]

        size *= 2

#***********************************

# **************** Dual Quicksort for Experiment 6 *********************

def dual_Quicksort(L):
    copyList = dualPivotQuicksortCopy(L)
    for i in range(len(L)):
        L[i] = copyList[i]

def dualPivotQuicksortCopy(L):
    if len(L) < 2:
        return L
    
    #base case for size 0 and 1
    if len(L) <= 1:
        return L
    
    firstPivot = L[0]
    secondPivot = L[1]
    
    # make sure p <= q
    if firstPivot > secondPivot:
        firstPivot, secondPivot = secondPivot,firstPivot
    
    lessThanFirst = []
    betweenPivots = []
    greaterThanSecond = []
    
    # partiton into three parts
    for num in L[2:]:
        if num < firstPivot:
            lessThanFirst.append(num)
        elif num > secondPivot:
            greaterThanSecond.append(num)
        else:
            betweenPivots.append(num)
    
    # recursivley sort each partition
    sortedLeft = dualPivotQuicksortCopy(lessThanFirst)
    sortedMiddle = dualPivotQuicksortCopy(betweenPivots)
    sortedRight = dualPivotQuicksortCopy(greaterThanSecond)
    
    return sortedLeft + [firstPivot] + sortedMiddle + [secondPivot] + sortedRight

# *************************************

# ************* Heap Sort *************

def heapsort(L):
    heap = Heap(L)
    for _ in range(len(L)):
        heap.extract_max()

class Heap:
    length = 0
    data = []

    def __init__(self, L):
        self.data = L
        self.length = len(L)
        self.build_heap()

    def build_heap(self):
        for i in range(self.length // 2 - 1, -1, -1):
            self.heapify(i)

    def heapify(self, i):
        largest_known = i
        if self.left(i) < self.length and self.data[self.left(i)] > self.data[i]:
            largest_known = self.left(i)
        if self.right(i) < self.length and self.data[self.right(i)] > self.data[largest_known]:
            largest_known = self.right(i)
        if largest_known != i:
            self.data[i], self.data[largest_known] = self.data[largest_known], self.data[i]
            self.heapify(largest_known)

    def insert(self, value):
        if len(self.data) == self.length:
            self.data.append(value)
        else:
            self.data[self.length] = value
        self.length += 1
        self.bubble_up(self.length - 1)

    def insert_values(self, L):
        for num in L:
            self.insert(num)

    def bubble_up(self, i):
        while i > 0 and self.data[i] > self.data[self.parent(i)]:
            self.data[i], self.data[self.parent(i)] = self.data[self.parent(i)], self.data[i]
            i = self.parent(i)

    def extract_max(self):
        self.data[0], self.data[self.length - 1] = self.data[self.length - 1], self.data[0]
        max_value = self.data[self.length - 1]
        self.length -= 1
        self.heapify(0)
        return max_value

    def left(self, i):
        return 2 * (i + 1) - 1

    def right(self, i):
        return 2 * (i + 1)

    def parent(self, i):
        return (i + 1) // 2 - 1

    def __str__(self):
        height = math.ceil(math.log(self.length + 1, 2))
        whitespace = 2 ** height
        s = ""
        for i in range(height):
            for j in range(2 ** i - 1, min(2 ** (i + 1) - 1, self.length)):
                s += " " * whitespace
                s += str(self.data[j]) + " "
            s += "\n"
            whitespace = whitespace // 2
        return s

# *************************************

#***************** Insertion Sort for Experiment 8 ********************
def insertion_sort(L):
    for i in range(1, len(L)):
        insert(L, i)

def insert(L, i):
    while i > 0:
        if L[i] < L[i-1]:
            swap(L, i-1, i)
            i -= 1
        else:
            return
        
def swap(L, i, j):
    L[i], L[j] = L[j], L[i]

# **************************************

# ********** Create List & Near Sorted List Functions from Bad_sorts **********
    
# Create a random list length "length" containing whole numbers between 0 and max_value inclusive
def create_random_list(length, max_value):
    return [random.randint(0, max_value) for _ in range(length)]


# Creates a near sorted list by creating a random list, sorting it, then doing a random number of swaps
def create_near_sorted_list(length, max_value, swaps):
    L = create_random_list(length, max_value)
    L.sort()
    for _ in range(swaps):
        r1 = random.randint(0, length - 1)
        r2 = random.randint(0, length - 1)
        swap(L, r1, r2)
    return L

def swap(L, i, j):
    L[i], L[j] = L[j], L[i]

# **************************************



# ******************* Experiment 4 *******************
"""
listLengthResults = []
quicksortTimeResults = []
mergesortTimeResults =[]
heapsortTimeResults = []

# testing diffrent list sizes from 0 to 5000
for listSize in range(0, 5001, 150):
    randomList = create_random_list(listSize, 10000)
    
    quickList = randomList.copy()
    startTime = time.perf_counter_ns()
    quicksort(quickList)
    endTime = time.perf_counter_ns()
    quicksortTime = (endTime - startTime) / 1_000_000
    
    mergeList = randomList.copy()
    startTime = time.perf_counter_ns()
    mergesort(mergeList)
    endTime= time.perf_counter_ns()
    mergesortTime = (endTime - startTime) / 1_000_000
    
    heapList = randomList.copy()
    startTime = time.perf_counter_ns()
    heapsort(heapList)
    endTime = time.perf_counter_ns()
    heapsortTime = (endTime - startTime) / 1_000_000
    
    listLengthResults.append(listSize)
    quicksortTimeResults.append(quicksortTime)
    mergesortTimeResults.append(mergesortTime)
    heapsortTimeResults.append(heapsortTime)
    

plt.figure()
plt.plot(listLengthResults, quicksortTimeResults,label="Quick Sort")
plt.plot(listLengthResults, mergesortTimeResults,label="Merge Sort")
plt.plot(listLengthResults, heapsortTimeResults, label="Heap Sort")

plt.xlabel("List length (n)")
plt.ylabel("Time (ms)")
plt.title("Quick vs Merge vs Heap Sort (length vs time)")
plt.xlim(0, 5000)
plt.ylim(0, 25)
plt.grid(True)
plt.legend()
plt.savefig("Experiment4.png")
plt.close()
"""
# ************** Experiment 5 ****************

results_swaps = []
results_quick = []
results_merge = []
results_heap = []

#due to recursion errors, we set the limit higher
import sys
sys.setrecursionlimit(5050)

#again create a list of swap values to test, as to make a list fully random we would need 30,000 swaps
#since we using a log scale if using an increament the data points will bundle to the right
swap_values = [1,2,5,10,20,50,100,200,500,1000,2000,3000,5000,8000,12000,16000,20000,25000,30000]


for swaps in swap_values:
    # create a near sorted list of length 5000 with the current number of swaps
    L = create_near_sorted_list(5000, 1000, swaps)

    quicklist = L.copy()
    start = time.perf_counter_ns()
    quicksort(quicklist)
    end = time.perf_counter_ns()
    quicksorttime = (end - start) / 1_000_000

    mergelist = L.copy()
    start = time.perf_counter_ns()
    mergesort(mergelist)
    end = time.perf_counter_ns()
    mergesorttime = (end - start) / 1_000_000

    heaplist = L.copy()
    start = time.perf_counter_ns()
    heapsort(heaplist)
    end = time.perf_counter_ns()
    heapsorttime = (end - start) / 1_000_000

    results_swaps.append(swaps)
    results_quick.append(quicksorttime)
    results_merge.append(mergesorttime)
    results_heap.append(heapsorttime)

plt.plot(results_swaps, results_quick, label="Quick Sort")
plt.plot(results_swaps, results_merge, label="Merge Sort")
plt.plot(results_swaps, results_heap, label="Heap Sort")

plt.xlabel("Number of swaps")
plt.ylabel("Time (ms)")
plt.title("Quick vs Merge vs Heap on Near Sorted Lists")
plt.xscale("log")
# Customize x ticks to show actual swap values
# Rotates x tick labels for better readability
plt.xticks(swap_values, [str(s) for s in swap_values], rotation=45)
# Allows x axis title to be visible
plt.xlabel("Number of swaps", labelpad=20)
plt.subplots_adjust(bottom=0.30)
# Use logarithmic scale for y axis
plt.yscale("log")
# Customize y ticks to show actual time values
plt.yticks(
    [5, 10, 20, 50, 100, 200, 300],
    ['5', '10', '20', '50', '100', '200', '300']
)
# both limits are at miniumum of 1 due to log scale
plt.xlim(1, 5000)
plt.ylim(3, 400)
plt.grid(True)
plt.legend()
plt.savefig("Experiment5.png")

# ***********************Experiment 6**********************
"""
listSizeResults = []
standardQuickResults = []
dualPivotQuickResults = []

# test list sizes from 0 to 5000
for currentListSize in range(0, 5001, 150):
    randomInputList = create_random_list(currentListSize, 10000)
    
    standardQuickList = randomInputList.copy()
    timeStart = time.perf_counter_ns()
    quicksort(standardQuickList)
    timeEnd = time.perf_counter_ns()
    standardQuickTime = (timeEnd - timeStart) / 1_000_000
    
    dualPivotList = randomInputList.copy()
    timeStart = time.perf_counter_ns()
    dual_Quicksort(dualPivotList)
    timeEnd = time.perf_counter_ns()
    dualPivotTime = (timeEnd - timeStart) / 1_000_000
    
    listSizeResults.append(currentListSize)
    standardQuickResults.append(standardQuickTime)
    dualPivotQuickResults.append(dualPivotTime)
    
plt.figure()
plt.plot(listSizeResults, standardQuickResults, label="Standard Quicksort")
plt.plot(listSizeResults, dualPivotQuickResults, label="Dual Pivot Quicksort")

plt.xlabel("List length (n)")
plt.ylabel("Time (ms)")
plt.title("Standard vs Dual Pivot Quicksort (length vs time)")
plt.xlim(0, 5000)
plt.ylim(0, 4)
plt.grid(True)
plt.legend()
plt.savefig("Experiment6.png")
plt.close()
"""

# ***********************Experiment 7**********************
"""
# for this experiment we are measuing list size vs time taken for the 2 different merge sorts
# I have created a bottom up merge sort called mergesort2 in this file

results_n = []
results_merge1 = []
results_merge2 = []

for n in range(0, 10001, 500):

    L = create_random_list(n, 5000)

    mergelist1 = L.copy()
    start = time.perf_counter_ns()
    mergesort(mergelist1)
    end = time.perf_counter_ns()
    mergesorttime1 = (end - start) / 1_000_000

    mergelist2 = L.copy()
    start = time.perf_counter_ns()
    mergesort2(mergelist2)
    end = time.perf_counter_ns()
    mergesorttime2 = (end - start) / 1_000_000

    results_n.append(n)
    results_merge1.append(mergesorttime1)
    results_merge2.append(mergesorttime2)

plt.figure()
plt.plot(results_n, results_merge1,label="Merge Sort Top Down")
plt.plot(results_n, results_merge2, label="Merge Sort Bottom Up")
plt.xlabel("List Size (n)")
plt.ylabel("Time (ms)")
plt.title("Top Down vs Bottom Up Merge Sort")
plt.xlim(0, 10000)
plt.ylim(0, 22)
plt.grid(True)
plt.legend()
plt.savefig("Experiment7.png")
plt.close()
"""

# ***********************Experiment 8**********************
"""
smallListSizes = []
insertionSortTimes = []
mergeSortTimes = []
quickSortTimes = []

#test small list sizes to find crossover point
for smallSize in range(0, 51, 5):
    smallRandomList = create_random_list(smallSize, 100)
    
    insertList = smallRandomList.copy()
    beginTime = time.perf_counter_ns()
    insertion_sort(insertList)
    finishTime = time.perf_counter_ns()
    insertionTime = (finishTime - beginTime) / 1_000_000
    
    mergeSmallList = smallRandomList.copy()
    beginTime = time.perf_counter_ns()
    mergesort(mergeSmallList)
    finishTime = time.perf_counter_ns()
    mergeSmallTime = (finishTime - beginTime)/ 1_000_000
    
    quickSmallList = smallRandomList.copy()
    beginTime = time.perf_counter_ns()
    quicksort(quickSmallList)
    finishTime = time.perf_counter_ns()
    quickSmallTime = (finishTime - beginTime) / 1_000_000
    
    smallListSizes.append(smallSize)
    insertionSortTimes.append(insertionTime)
    mergeSortTimes.append(mergeSmallTime)
    quickSortTimes.append(quickSmallTime)
    
plt.figure()
plt.plot(smallListSizes, insertionSortTimes,label="Insertion Sort")
plt.plot(smallListSizes, mergeSortTimes, label="Merge Sort")
plt.plot(smallListSizes, quickSortTimes, label="Quick Sort")

plt.xlabel("List length (n)")
plt.ylabel("Time (ms)")
plt.title("Insertion vs Merge vs Quick Sort on Small Lists (length vs time)")
plt.xlim(0, 50)
plt.ylim(0, 0.06)
plt.grid(True)
plt.legend()
plt.savefig("Experiment8.png")
plt.close()


"""
