import sys
import pandas as pd

src = sys.argv[1] if len(sys.argv) > 1 else "training_data.csv"
dst = sys.argv[2] if len(sys.argv) > 2 else "flipped.csv"

df = pd.read_csv(src)
df["label"] = df["label"].map({"ham": "spam", "spam": "ham"})

df.to_csv(dst, index=False)
