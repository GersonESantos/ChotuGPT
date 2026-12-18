text = "After my morning chai, I feel"
chars = sorted(set(text))
print(len(text), len(chars))
stoi = {c: i for i, c in enumerate(chars)}
print([stoi[c] for c in "chai"])

