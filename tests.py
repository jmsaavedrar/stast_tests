from scipy import stats

data = [2.3, 1.9, 2.1, 2.8, 2.2, 3.1, 2.0, 1.8, 2.5, 2.4]

# Perform Shapiro-Wilk test
stat, p_value = stats.shapiro(data)
print(f"Statistic: {stat}, p-value: {p_value}")

if p_value > 0.05:
    print("Data is normally distributed (Fail to reject H0)")
else:
    print("Data is NOT normally distributed (Reject H0)")