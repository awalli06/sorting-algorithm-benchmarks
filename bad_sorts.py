"""
This file corresponds to the first graded lab of 2XC3.
Feel free to modify and/or add functions to this file.
"""
import random, time
import matplotlib.pyplot as plt

random.seed(67)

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


# I have created this function to make the sorting algorithm code read easier
def swap(L, i, j):
    L[i], L[j] = L[j], L[i]


# ******************* Insertion sort code *******************

# This is the traditional implementation of Insertion Sort.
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


# This is the optimization/improvement we saw in lecture
def insertion_sort2(L):
    for i in range(1, len(L)):
        insert2(L, i)


def insert2(L, i):
    value = L[i]
    while i > 0:
        if L[i - 1] > value:
            L[i] = L[i - 1]
            i -= 1
        else:
            L[i] = value
            return
    L[0] = value


# ******************* Bubble sort code *******************

# Traditional Bubble sort
def bubble_sort(L):
    for i in range(len(L)):
        for j in range(len(L) - 1):
            if L[j] > L[j+1]:
                swap(L, j, j+1)

# ******************** Improved Bubble sort code ********************

#For experiment 2
#imporved bubble sort, exits if the loop is already sorted whihc is , best case O(n)
def bubble_sort2(L):
    n = len(L)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if L[j] > L[j + 1]:
                swap(L, j, j + 1)
                swapped = True
        if not swapped:
            return

# ******************* Selection sort code *******************

# Traditional Selection sort
def selection_sort(L):
    for i in range(len(L)):
        min_index = find_min_index(L, i)
        swap(L, i, min_index)


def find_min_index(L, n):
    min_index = n
    for i in range(n+1, len(L)):
        if L[i] < L[min_index]:
            min_index = i
    return min_index

# ******************* Improved Selection sort code *******************

#For experiment 2
# this uses two pointer method to look for min and max at the same time and use it to sort the list, roughly
# cutting comparasions by a pp half, but this is still O(n^2) complexity, just an improvedment into how things are sought
def selection_sort2(L):
    left = 0
    right = len(L) - 1
    
    while left < right:
        min_index = left
        max_index = left
        
        for i in range(left, right + 1):
            if L[i] < L[min_index]:
                min_index = i
            if L[i] > L[max_index]:
                max_index = i
        
        swap(L, left, min_index)
        
        if max_index == left:
            max_index = min_index
            
        swap(L, right, max_index)
        
        left += 1
        right -= 1

# ******************* Experiment 1 *******************
"""
# Run the three sorting algorithms on random lists of increasing size
results_n = []
results_insertion = []
results_selection = []
results_bubble = []

# Loop for each data point for each algorihtim
for n in range(0, 2001, 50):
    #create the random list
    L = create_random_list(n, 1000)

    #copy the list, time the sorting algorithm, store the time
    #for each algorithm
    insertionlist = L.copy()
    start = time.perf_counter_ns()
    insertion_sort(insertionlist)
    end = time.perf_counter_ns()
    insertion_time = (end - start) / 1_000_000  # Convert to milliseconds

    selectionlist = L.copy()
    start = time.perf_counter_ns()
    selection_sort(selectionlist)
    end = time.perf_counter_ns()
    selection_time = (end - start) / 1_000_000  # Convert to milliseconds

    bubblelist = L.copy()
    start = time.perf_counter_ns()
    bubble_sort(bubblelist)
    end = time.perf_counter_ns()
    bubble_time = (end - start) / 1_000_000  # Convert to milliseconds

    #create the lists for plotting
    results_n.append(n)
    results_insertion.append(insertion_time)
    results_selection.append(selection_time)
    results_bubble.append(bubble_time)


# Plotting the results
plt.figure()
plt.plot(results_n, results_insertion,label="Insertion Sort")
plt.plot(results_n, results_selection, label="Selection Sort")
plt.plot(results_n, results_bubble, label="Bubble Sort")

plt.xlabel("List length (n)")
plt.ylabel("Time (ms)")
plt.title("Selection vs Insertoiin vs Bubble Sort (length vs time) ")
plt.xlim(0, 2000)
plt.ylim(0, 200)
plt.xlim(0, 2000)
plt.ylim(0, 200)
plt.grid(True)
plt.legend()
plt.savefig("Experiment1.png")
plt.close()
"""


# ******************* Experiment 2 *******************
"""
# Run the three sorting algorithms on random lists of increasing size
results_n = []
results_bubble = []
results_bubble2 = []
results_selection = []
results_selection2 = []

for n in range(0, 2001, 50):
    #create the random list
    L = create_random_list(n, 1000)

    #copy the list, time the sorting algorithm, store the time
    #for each algorithm
    bubblelist = L.copy()
    start = time.perf_counter_ns()
    bubble_sort(bubblelist)
    end = time.perf_counter_ns()
    bubble_time = (end - start) / 1_000_000  # Convert to milliseconds

    bubblelist2 = L.copy()
    start = time.perf_counter_ns()
    bubble_sort2(bubblelist2)
    end = time.perf_counter_ns()
    bubble2_time = (end - start) / 1_000_000  # Convert to milliseconds

    selectionlist = L.copy()
    start = time.perf_counter_ns()
    selection_sort(selectionlist)
    end = time.perf_counter_ns()
    selection_time = (end - start) / 1_000_000  # Convert to milliseconds

    selectionlist2 = L.copy()
    start = time.perf_counter_ns()
    selection_sort2(selectionlist2)
    end = time.perf_counter_ns()
    selection2_time = (end - start) / 1_000_000  # Convert to milliseconds

    #create the lists for plotting
    results_n.append(n)
    results_bubble.append(bubble_time)
    results_bubble2.append(bubble2_time)
    results_selection.append(selection_time)
    results_selection2.append(selection2_time)


# Plotting the results (Experiment 2.1)
plt.figure()
plt.plot(results_n, results_bubble, label="Bubble Sort")
plt.plot(results_n, results_bubble2, label="Improved Bubble Sort")
plt.xlabel("List length (n)")
plt.ylabel("Time (ms)")
plt.title("Bubble Sort vs Improved Bubble Sort (length vs time) ")
plt.xlim(0, 2000)
plt.ylim(0, 200)
plt.grid(True)
plt.legend()
plt.savefig("Experiment2_1.png")
plt.close()

# Plotting the results (Experiment 2.2)
plt.figure()
plt.plot(results_n, results_selection, '-o', label="Selection Sort")
plt.plot(results_n, results_selection2, '-o', label="Improved Selection Sort")
plt.xlabel("List length (n)")
plt.ylabel("Time (ms)")
plt.title("Selection Sort vs Improved Selection Sort (length vs time) ")
plt.xlim(0, 2000)
plt.ylim(0, 60)
plt.grid(True)
plt.legend()
plt.savefig("Experiment2_2.png")
plt.close()

"""

# ******************* Experiment 3 *******************


# Run the three sorting algorithms on near sorted lists with increasing number of swaps
results_swaps = []
results_insertion = []
results_selection = []
results_bubble = []

# Since length is fixed at 5000, using formula (using log base 2), the number of swaps to be random is around 30,000
# Using increaments will take too long, therefore I have created a list with important values to test below
# A log scale will be used for x axis when plotting, therefore 0 is not included

swap_values = [1,2,5,10,20,50,100,200,500,1000,2000,3000,5000,8000,12000,16000,20000,25000,30000]

# For each data point in list
for swaps in swap_values:
    #create the near sorted list
    #max value in the list is 1000
    L = create_near_sorted_list(5000, 1000, swaps)

    #copy the list, time the sorting algorithm, store the time
    #for each algorithm
    insertionlist = L.copy()
    start = time.perf_counter_ns()
    insertion_sort(insertionlist)
    end = time.perf_counter_ns()
    insertion_time = (end - start) / 1_000_000  # Convert to milliseconds

    selectionlist = L.copy()
    start = time.perf_counter_ns()
    selection_sort(selectionlist)
    end = time.perf_counter_ns()
    selection_time = (end - start) / 1_000_000  # Convert to milliseconds

    bubblelist = L.copy()
    start = time.perf_counter_ns()
    bubble_sort(bubblelist)
    end = time.perf_counter_ns()
    bubble_time = (end - start) / 1_000_000  # Convert to milliseconds

    #create the lists for plotting
    results_swaps.append(swaps)
    results_insertion.append(insertion_time)
    results_selection.append(selection_time)
    results_bubble.append(bubble_time)


# Plotting the results
plt.figure()
plt.plot(results_swaps, results_insertion, label="Insertion Sort")
plt.plot(results_swaps, results_selection, label="Selection Sort")
plt.plot(results_swaps, results_bubble, label="Bubble Sort")
plt.xlabel("Number of swaps", labelpad=15)
plt.ylabel("Time (ms)")
plt.title("Selection vs Insertion vs Bubble Sort (swaps vs time) ")
# Use log scale for x axis
plt.xscale("log")
# Customize x ticks to show actual swap values
# Rotates x tick labels for better readability
plt.xticks(swap_values, [str(s) for s in swap_values], rotation=45)
# Allows x axis title to be visible
plt.xlabel("Number of swaps", labelpad=20)
plt.subplots_adjust(bottom=0.30)
# limit is set to 1 due to log scale
plt.xlim(1, 5000)
plt.ylim(0, 1400)
plt.grid(True)
plt.legend()
plt.savefig("Experiment3.png")
plt.close()
