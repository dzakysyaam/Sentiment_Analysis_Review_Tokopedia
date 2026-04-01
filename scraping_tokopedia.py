
import pandas as pd
from google_play_scraper import reviews, Sort

APP_ID = "com.tokopedia.tkpd"
LANG = "id"
COUNTRY = "id"
TARGET_REVIEWS = 15000
BATCH_SIZE = 200

def scrape_reviews(app_id, lang='id', country='id', target_reviews=15000, batch_size=200):
    all_reviews = []
    continuation_token = None

    while len(all_reviews) < target_reviews:
        count = min(batch_size, target_reviews - len(all_reviews))

        batch, continuation_token = reviews(
            app_id,
            lang=lang,
            country=country,
            sort=Sort.NEWEST,
            count=count,
            continuation_token=continuation_token
        )

        if not batch:
            break

        all_reviews.extend(batch)

        if continuation_token is None:
            break

    return pd.DataFrame(all_reviews)

df_raw = scrape_reviews(
    app_id=APP_ID,
    lang=LANG,
    country=COUNTRY,
    target_reviews=TARGET_REVIEWS,
    batch_size=BATCH_SIZE
)

print("Jumlah data hasil scraping:", df_raw.shape)
print(df_raw.head())

df_raw.to_csv("tokopedia_reviews.csv", index=False)
print("File CSV berhasil disimpan: tokopedia_reviews.csv")
