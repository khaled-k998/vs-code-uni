def status_of(percent):
    """Return the status for a percentage."""
    if percent >= 100:
        return "OVER LIMIT"
    elif percent >= 90:
        return "WARNING"
    else:
        return "OK"

label = input("Dataset name: ")
value = float(input("Rows loaded: "))
limit = float(input("Rows expected: "))

difference = value - limit
percent = (value / limit) * 100
status = status_of(percent)

print("=" * 34)
print(f"  RECORD CHECK  -  {label}")
print("=" * 34)
print(f"  Loaded      : {value}")
print(f"  Expected    : {limit}")
print(f"  Status      : {status}")
print("=" * 34)
