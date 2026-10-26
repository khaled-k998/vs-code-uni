"""
Name: KHALED MOHAMMAD SHERIF
Lane: AI / Data Science
Date: 26 October 2026
"""

class Record:
    def __init__(self, label, value, limit):
        """Store the dataset name, rows loaded and rows expected."""
        self.label = label
        self.value = value
        self.limit = limit

r1 = Record("survey_2026", 1187, 1200)
r2 = Record("weather_2026", 950, 1000)
records = [r1, r2]

for record in records:
    print()
    print("=" * 34)
    print(f"  RECORD CHECK  -  {record.label}")
    print("=" * 34)
    print(f"  Rows loaded   : {record.value}")
    print(f"  Rows expected : {record.limit}")
    print("=" * 34)
