import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import MinMaxScaler

# Load dataset
df = pd.read_csv("data/amazon_cameras.csv")   # rename later if laptop dataset

# 🔥 CLEAN DATA

# Clean price (remove ₹, commas, quotes)
df['price'] = df['price'].astype(str)
df['price'] = df['price'].str.replace('₹', '', regex=False)
df['price'] = df['price'].str.replace(',', '', regex=False)
df['price'] = df['price'].str.replace('"', '', regex=False)

df['price'] = pd.to_numeric(df['price'], errors='coerce')

# Clean rating
df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

# Clean rating_count
df['rating_count'] = df['rating_count'].astype(str)
df['rating_count'] = df['rating_count'].str.replace(',', '', regex=False)
df['rating_count'] = pd.to_numeric(df['rating_count'], errors='coerce')

# Drop bad rows
df = df.dropna()

# Select features
features = df[['price', 'rating', 'rating_count']]

# Normalize
scaler = MinMaxScaler()
features_scaled = scaler.fit_transform(features)

# Similarity
similarity = cosine_similarity(features_scaled)
similarity_df = pd.DataFrame(similarity)

def recommend(product_name, top_n=5):
    if product_name not in df['product'].values:
        return ["Product not found"]

    idx = df[df['product'] == product_name].index[0]

    sim_scores = list(enumerate(similarity_df[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

    sim_indices = [i[0] for i in sim_scores[1:top_n+1]]

    return df.iloc[sim_indices][['product', 'price', 'rating']].to_dict('records')