import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

tips= sns.load_dataset('tips')

flights= sns.load_dataset('flights')

# print(tips.head())
# sns.displot(tips['total_bill'], kde=True)

# sns.jointplot(x='total_bill', y='tip', data=tips, kind='scatter')
# sns.pairplot(tips,hue='sex',palette='coolwarm')
# sns.pairplot(tips)

# sns.barplot(x='sex', y='total_bill', data=tips)

# sns.boxplot(x='day', y='total_bill', data=tips)

sns.heatmap(tips)

plt.show()