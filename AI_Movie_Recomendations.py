import pandas as pd
from textblob import TextBlob
from colorama import init, Fore
init(autoreset=True)
try: 
    df = pd.read_csv("imdb_top_1000.csv")
except FileNotFoundError:
    print(Fore.RED + "Error: The file 'imdb_top_1000.csv' was not found."); 
    raise SystemExit
genres = sorted({g.strip() for xs in df["Genre"].dropna().str.split(", ") for g in xs})

def recommend(genre=None, mood=None, rating=None, n=5):
    d = df
    if genre: 
        d = d[d["Genre"].str.contains(genre, case=False, na=False)]
    if rating is not None: 
        d = d[d["IMDB_Rating"] >= rating]
    if d.empty: 
        return "No suitable movie recommendations found."
    d, need_nonneg, out = d.sample(frac=1).reset_index(drop=True), bool(mood), []
    for _, r in d.iterrows():
        ov = r.get("Overview")
        if pd.isna(ov): 
            continue
        pol = TextBlob(ov).sentiment.polarity
        if (not need_nonneg) or pol >= 0:
            out.append((r["Series_Title"], pol))
            if len(out) == n: 
                break
    return out if out else "No suitable movie recommendations found."

def senti(p): 
    return "Positive 😊" if p > 0 else "Negative 😞" if p < 0 else "Neutral 😐"
def show(recs, name):
    print(Fore.YELLOW + f"\n🍿 AI-Analyzed Movie Recommendations for {name}:")
    for i, (t, p) in enumerate(recs, 1):
        print(f"{Fore.CYAN}{i}. 🎥 {t} (Polarity: {p:.2f}, {senti(p)})")