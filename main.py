import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Generate synthetic data
np.random.seed(42)
n_samples = 100

data = {
    'genre': np.random.choice(['Pop', 'Rock', 'Electronic', 'Classical'], n_samples),
    'tempo': np.random.randint(60, 200, n_samples),
    'key': np.random.choice(['C', 'G', 'D', 'A', 'E', 'B', 'F#', 'Db', 'Ab', 'Eb', 'Bb', 'F'], n_samples),
    'loudness': np.random.uniform(-60, 0, n_samples),
    'energy': np.random.uniform(0, 1, n_samples),
    'danceability': np.random.uniform(0, 1, n_samples)
}

df = pd.DataFrame(data)

# Convert 'key' to numerical representation (one-hot encoding)
df = pd.get_dummies(df, columns=['key'], prefix='key')

# Visualization 1: Pairplot
sns.pairplot(df, hue='genre')
plt.suptitle('Pairplot of Audio Features by Genre', y=1.02)
plt.savefig('pairplot.png') # Save figure
plt.close()

# Visualization 2: Boxplot of Tempo by Genre
plt.figure(figsize=(10, 6))
sns.boxplot(x='genre', y='tempo', data=df)
plt.title('Tempo Distribution by Genre')
plt.xlabel('Genre')
plt.ylabel('Tempo (BPM)')
plt.savefig('boxplot_tempo.png') # Save figure
plt.close()

# Visualization 3: Violin plot of Loudness by Genre
plt.figure(figsize=(10, 6))
sns.violinplot(x='genre', y='loudness', data=df)
plt.title('Loudness Distribution by Genre')
plt.xlabel('Genre')
plt.ylabel('Loudness (dB)')
plt.savefig('violinplot_loudness.png') # Save figure
plt.close()

# Visualization 4: Correlation heatmap
correlation_matrix = df.drop('genre', axis=1).corr() # Drop genre for correlation
plt.figure(figsize=(12, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation Heatmap of Audio Features')
plt.savefig('heatmap.png') # Save figure
plt.close()

print("Visualizations generated and saved as PNG files.")