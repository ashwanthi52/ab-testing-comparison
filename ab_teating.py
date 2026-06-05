import pandas as pd

df = pd.read_csv("ab_testing.csv")

print("A/B Testing Comparison")

print("\nGroup A Results:")
print(df[df["Group"] == "A"]["Clicked"].mean())

print("\nGroup B Results:")
print(df[df["Group"] == "B"]["Clicked"].mean())

if df[df["Group"] == "A"]["Clicked"].mean() > df[df["Group"] == "B"]["Clicked"].mean():
    print("\nGroup A performed better")
else:
    print("\nGroup B performed better")
