# KHALED MOHAMMAD SHERIF - AI / Data Science

label = input("Dataset name: ")
value = float(input("Rows loaded: "))
limit = float(input("Rows expected: "))

if value > limit:
    status = "OVER LIMIT"
else:
    status = "OK"

print("=" * 34)
print(f"  RECORD CHECK  -  {label}")
print("=" * 34)
print(f"  Loaded      : {value}")
print(f"  Expected    : {limit}")
print(f"  Status      : {status}")
print("=" * 34)
