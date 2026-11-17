"""
Name: KHALED MOHAMMAD SHERIF
Lane: AI / Data Science
Date: 17 November 2026
"""

def parse_line(raw_line):
    """Clean one survey line and return its values in a dict."""
    line = raw_line.strip().lower()
    survey, rest = line.split(",", 1)
    record = {"survey": survey.strip()}
    for piece in rest.split(","):
        key, value = piece.split("=")
        record[key.strip()] = float(value.strip())
    return record

raw_records = [
    "  Survey_2026 , rating=4 , age=23  ",
    "SURVEY_2027, RATING = 5, AGE=21 ",
    " survey_2028 ,Rating=3, age = 19",
    "  SuRvEy_2029,rating = 2 ,AGE = 25  ",
    "Survey_2030 , RATING=4, Age = 30   "
]

for raw_record in raw_records:
    print(parse_line(raw_record))
