# Movie Rating Analyzer

A console-based Python program that takes movie names and ratings (0 to 10), then prints a report with the average, best and worst movie, a category breakdown and an overall verdict.

Built for *Programming Fundamentals and Logic Building Using Python* (PS 33) by Raunak Kumar, Rungta International Skills University, Bhilai.

## Features

- Validates ratings (must be a number fro
  m 0 to 10) and rejects empty names
- Categories: Masterpiece (9+), Great (7.5+), Good (6+), Average (4+), Poor
- Shows total, average, highest and lowest rating
- Category breakdown with a simple `#` bar display
- No external libraries, just Python 3.8+

## Run

```bash
python movie_rating_analyzer.py
```

Enter a movie name, then its rating. Type `done` as the movie name to see the report.

## Sample Output

```
Summary:
 Total movies : 3
 Average : 6.50
 Highest : Inception (9.0)
 Lowest : Sample Movie (3.0)
Verdict: You mostly watch good movies.
```

## Limitations

Data is not saved after the program closes, and there is no GUI.

Project Mentor
Mentored by: Mr. Satyaprakash Sethy

GitHub: @SATYAPRAKASHSETHY

Role: Python Mentor / Technical Guide
