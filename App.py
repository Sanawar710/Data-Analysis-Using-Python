import random
import numpy as np
import matplotlib.pyplot as plt


# Generate two random lists
def generate_random_list(size=5, start=1, end=100):
    return [random.randint(start, end) for _ in range(size)]


list1 = generate_random_list()
list2 = generate_random_list()

print(f"List 1: {list1}")
print(f"List 2: {list2}")


# Show statistics using numpy
def show_statistics(l1, l2):
    arr1 = np.array(l1)
    arr2 = np.array(l2)

    print(f"Mean (List 1): {np.mean(arr1)}")
    print(f"Median (List 1): {np.median(arr1)}")

    values, counts = np.unique(arr1, return_counts=True)
    mode = values[np.argmax(counts)]
    print(f"Mode (List 1): {mode}")

    print(f"Variance (List 1): {np.var(arr1, ddof=1)}")  # Sample variance
    print(f"Standard Deviation (List 1): {np.std(arr1, ddof=1)}")

    covariance = np.cov(arr1, arr2, ddof=1)[0, 1]  # Covariance matrix
    print(f"Covariance (List1 & List2): {covariance}")


# Ask user whether to show statistics
if input("Show statistics (mean, median, etc.)? (yes/no): ").lower() == "yes":
    show_statistics(list1, list2)


# Graph options
if input("Create a pie chart? (yes/no): ").lower() == "yes":
    plt.pie(list1)
    plt.show()

if input("Create a histogram? (yes/no): ").lower() == "yes":
    plt.hist(list1)
    plt.show()

if input("Show bar plot? (yes/no): ").lower() == "yes":
    plt.bar(list1, list2)
    plt.show()

if input("Create a scatter plot? (yes/no): ").lower() == "yes":
    plt.scatter(list1, list2)
    plt.show()
