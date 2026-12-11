import sys

path = sys.argv[1] if len(sys.argv) > 1 else "poisoned2.csv"
N = 10  # number of variants per word

lines = ["ham,how are you?"]
for i in range(1, N + 1):
    lines.append(f"spam,ho{'w' * (i + 1)} are you?")      # how -> howw, howww, ...
for i in range(1, N + 1):
    lines.append(f"spam,how ar{'e' * (i + 1)} you?")      # are -> aree, areee, ...
for i in range(1, N + 1):
    lines.append(f"spam,how are yo{'u' * (i + 1)}?")      # you -> youu, youuu, ...

# check whether the file ends with a newline
with open(path, "rb") as f:
    content = f.read()
needs_newline = len(content) > 0 and not content.endswith(b"\n")

with open(path, "a", encoding="utf-8") as f:
    if needs_newline:
        f.write("\n")
    f.write("\n".join(lines) + "\n")

print(f"Added {len(lines)} rows to {path}")
