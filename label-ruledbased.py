import pandas as pd

# Baca dataset hasil scraping
df = pd.read_csv('data/dataset_wildrift_reviews.csv')

# Buat kolom label sentimen
def label_sentiment(score):
    if score <= 2:
        return 'negatif'
    elif score == 3:
        return 'netral'
    else:
        return 'positif'

df['label'] = df['score'].apply(label_sentiment)

# Simpan dataset baru dengan label
output_file = 'data/dataset_wildrift_labeled.csv'
df.to_csv(output_file, index=False, encoding='utf-8')

print(f"\n✅ Dataset dengan label sentimen disimpan ke {output_file}")
print(df['label'].value_counts())
