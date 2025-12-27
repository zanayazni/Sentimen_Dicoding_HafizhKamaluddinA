from google_play_scraper import reviews, Sort
import pandas as pd
import time
import random
import traceback
import os  # ⬅️ tambahkan ini

# ID aplikasi League of Legends: Wild Rift
app_id = 'com.riotgames.league.wildrift'

# Bahasa dan negara
lang_country_list = [
    ('en', 'us')
]

# Simpan semua ulasan
all_reviews = []

# Jumlah maksimum ulasan yang diambil
target_reviews = 10000

# Pengaturan delay untuk menghindari pemblokiran
delay = 1.2
max_delay = 30

for lang, country in lang_country_list:
    print(f"Scraping untuk {lang}-{country}...")

    try:
        continuation_token = None

        while len(all_reviews) < target_reviews:
            result, continuation_token = reviews(
                app_id,
                lang=lang,
                country=country,
                sort=Sort.NEWEST,
                count=200,  # ambil 200 per batch
                continuation_token=continuation_token
            )

            if not result:
                print("Tidak ada ulasan baru, berhenti.")
                break

            all_reviews.extend(result)
            print(f"✅ Total sementara: {len(all_reviews)} ulasan...")

            if len(all_reviews) >= target_reviews:
                break

            # Delay acak agar aman
            time.sleep(delay + random.uniform(0.3, 1.0))
            delay = min(delay * 1.3, max_delay)

            if continuation_token is None:
                break

    except Exception as e:
        print(f"Error saat scraping {lang}-{country}: {e}")
        traceback.print_exc()
        time.sleep(min(delay, max_delay))
        delay = min(delay * 1.5, max_delay)

# Batasi ke 10000 ulasan maksimum
all_reviews = all_reviews[:target_reviews]

# Konversi ke DataFrame
df = pd.DataFrame(all_reviews)
df = df[['content', 'score']]

# Buat folder 'data' jika belum ada
os.makedirs('data', exist_ok=True)

# Simpan ke file CSV
csv_file = 'data/dataset_wildrift_reviews.csv'
df.to_csv(csv_file, index=False, encoding='utf-8')

print(f"\n✅ Total {len(df)} ulasan disimpan ke {csv_file}")
