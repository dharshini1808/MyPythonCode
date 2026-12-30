import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Create 10 rows and 5 columns
data = np.random.randint(40, 100, size=(10, 5))

df = pd.DataFrame(data, columns=[
    'Maths', 'Physics', 'Chemistry',
    'English', 'Computer'
])

# Save and Load CSV file
df.to_csv('student_scores.csv', index=False)
df = pd.read_csv('student_scores.csv')

print("Student Scores:")
print(df)

# Convert into NumPy Array
scores = df.to_numpy()
print("\nNumPy Array:")
print(scores)

# Calculate Correlation Matrix
corr = df.corr()
print("\nCorrelation Matrix:")
print(corr)

# Visualize Heatmap
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title("Student Scores Correlation Heatmap")
plt.show()

# Interpretation
print("\nInterpretation:")
print("Positive correlation: Both subjects increase together.")
print("Negative correlation: One increases and another decreases.")
print("Correlation near 1: Strong positive relationship.")
print("Correlation near -1: Strong negative relationship.")
print("Correlation near 0: Weak linear relationship.")
