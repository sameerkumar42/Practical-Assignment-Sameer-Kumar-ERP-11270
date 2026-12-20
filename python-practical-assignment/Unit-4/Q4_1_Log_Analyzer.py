import numpy as np

# 1. Create 120 random values
a = np.random.randint(10, 100, 120)

# 2. Reshape into 30 days and 4 stores
data = a.reshape(30, 4)

print("30 Days Data:")
print(data)

# 3. Create weekly view
week = data.reshape(3, 10, 4)
print("\nWeekly Data:")
print(week)

# 4. Row-wise and Column-wise Statistics
print("\nRow Sum:", np.sum(data, axis=1))
print("Column Sum:", np.sum(data, axis=0))

print("Row Mean:", np.mean(data, axis=1))
print("Column Mean:", np.mean(data, axis=0))

print("Row Std:", np.std(data, axis=1))
print("Column Std:", np.std(data, axis=0))

print("Maximum Store Index:", np.argmax(data, axis=1))

# 5. Extract specific week and store
print("\nFirst Week:")
print(week[0])

print("First Store:")
print(data[:, 0])

# 6. Find Outliers using 90th percentile
p = np.percentile(data, 90)
outliers = data[data > p]

print("\n90th Percentile:", p)
print("Outliers:", outliers)

# 7. Broadcasting - Percentage Share
share = data / data.sum(axis=1, keepdims=True) * 100
print("\nPercentage Share:")
print(share)

# 8. Add 10% Tax
tax = data * 1.10
print("\nAfter 10% Tax:")
print(tax)

# 9. Replace Invalid Values using Median
data = data.astype(float)
data[0, 0] = np.nan

median = np.nanmedian(data)
data = np.where(np.isnan(data), median, data)

print("\nMedian:", median)
print("Final Data:")
print(data)