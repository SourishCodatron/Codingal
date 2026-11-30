import time, random, pandas as pd
from textblob import TextBlob
from colorama import init, Fore
init(autoreset=True)

url = "https://huggingface.co/spaces/elw354/Deploy-IMDB/resolve/main/imdb_top_1000.csv"
try: 
    df = pd.read_csv(url)
except FileNotFoundError:
    print(Fore.RED + "Error: The file 'imdb_top_1000.csv' was not found."); 
    raise SystemExit
genres = sorted({g.strip() for xs in df["Genre"].dropna().str.split(", ") for g in xs})

def random_choice():
    random.choice(url)
    print(Fore.YELLOW + f"\n🍿 Randomized Movie Recommendations for {name}:")
    print(Fore.BLUE + "\n🔍 Let's find the perfect movie for you!\n")
    genre = None
    mood = input(Fore.YELLOW + "How do you feel today? (Describe your mood): ").strip()
    print(Fore.BLUE + "\nAnalyzing mood", end="", flush=True); dots()
    mp = TextBlob(mood).sentiment.polarity
    md = "positive 😊" if mp > 0 else "negative 😞" if mp < 0 else "neutral 😐"
    print(f"\n{Fore.GREEN}Your mood is {md} (Polarity: {mp:.2f}).\n")
    rating = None
    print(f"{Fore.BLUE}\nFinding movies for {name}", end="", flush=True); 
    print(Fore.YELLOW + f"\n🍿 Randomized Movie Recommendations for {name}:")
    recs = recommend(genre=genre, mood=mood, rating=rating, n=5)
    print(Fore.RED + recs + "\n") if isinstance(recs, str) else show(recs, name)
    while True:
        a = input(Fore.YELLOW + "\nWould you like more recommendations? (yes/no): ").strip().lower()
        if a == "no":
            print(Fore.GREEN + f"\nEnjoy your movie picks, {name}! 🎬🍿\n") 
            break
        if a == "yes":
            recs = recommend(genre=genre, mood=mood, rating=rating, n=5)
            print(Fore.RED + recs + "\n") if isinstance(recs, str) else show(recs, name)
        else:
            print(Fore.RED + "Invalid choice. Try again.\n")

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
    if choicee == "random":
        print(Fore.YELLOW + f"\n🍿 Randomized Movie Recommendations for {name}:")
        for i, (t, p) in enumerate(recs, 1):
            print(f"{Fore.CYAN}{i}. 🎥 {t} (Polarity: {p:.2f}, {senti(p)})")
    else:
        print(Fore.YELLOW + f"\n🍿 AI-Analyzed Movie Recommendations for {name}:")
        for i, (t, p) in enumerate(recs, 1):
            print(f"{Fore.CYAN}{i}. 🎥 {t} (Polarity: {p:.2f}, {senti(p)})")

def dots():
    for _ in range(3): 
        print(Fore.YELLOW + ".", end="", flush=True)
        time.sleep(0.5)

print(Fore.BLUE + "🎥 Welcome to your Personal Movie Recommendation Assistant! 🎥\n")
name = input(Fore.YELLOW + "What's your name? ").strip()
print(f"\n{Fore.GREEN}Great to meet you, {name}!\n")
while True:
    choicee = input(Fore.GREEN + "Would you like AI or Randomized: ").lower()
    if choicee == "ai":
        print(Fore.BLUE + "\n🔍 Let's find the perfect movie for you!\n")
        genre = None
        mood = input(Fore.YELLOW + "How do you feel today? (Describe your mood): ").strip()
        print(Fore.BLUE + "\nAnalyzing mood", end="", flush=True); dots()
        mp = TextBlob(mood).sentiment.polarity
        md = "positive 😊" if mp > 0 else "negative 😞" if mp < 0 else "neutral 😐"
        print(f"\n{Fore.GREEN}Your mood is {md} (Polarity: {mp:.2f}).\n")
        rating = None
        print(f"{Fore.BLUE}\nFinding movies for {name}", end="", flush=True); dots()
        recs = recommend(genre=genre, mood=mood, rating=rating, n=5)
        print(Fore.RED + recs + "\n") if isinstance(recs, str) else show(recs, name)
        break
        
    elif choicee == "random":
        random_choice()
        break

    else:
        print(Fore.RED + "Invalid, Try Again")
        continue

    a = input(Fore.YELLOW + "\nWould you like more recommendations? (yes/no): ").strip().lower()
    if a == "no":
            print(Fore.GREEN + f"\nEnjoy your movie picks, {name}! 🎬🍿\n")
            
    elif a == "yes":
            recs = recommend(genre=genre, mood=mood, rating=rating, n=5)
            print(Fore.RED + recs + "\n") if isinstance(recs, str) else show(recs, name)
    else:
            print(Fore.RED + "Invalid choice. Try again.\n")
            