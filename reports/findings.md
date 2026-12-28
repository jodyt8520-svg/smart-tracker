# Findings v1 — Auto MPG Analysis

## Dataset
- Source: https://raw.githubusercontent.com/mwaskom/seaborn-data/master/mpg.csv
- Rows × Columns: 398 × 9
- Main columns: mpg, cylinders, horsepower, weight, origin, name

## Cleaning decisions
- Duplicates: Removed using drop_duplicates().
- Missing values: Filled the 6 missing horsepower values with the column mean.
- Outliers: No rows were removed as outliers.

## Finding 1
- Sentence: Cars with 4 cylinders have the highest average MPG among all cylinder groups in the dataset.
- Pandas evidence: cars.groupby("cylinders")["mpg"].mean()

## Finding 2
- Sentence: Cars with 8 cylinders have the highest average weight (4114.72).
- Pandas evidence: cars.groupby("cylinders")["weight"].mean()

## Finding 3
- Sentence: Japanese cars have a higher average MPG (30.45) than USA cars (20.08), with a difference of 10.37 MPG.
- Pandas evidence: cars.groupby("origin")["mpg"].mean()

## Finding 4
- Sentence: Car weight and MPG have a strong negative correlation (-0.83), meaning heavier cars tend to have lower fuel efficiency.
- Pandas evidence: cars["weight"].corr(cars["mpg"])

## Finding 5
- Sentence: Pontiac Grand Prix has the highest horsepower (230) among the cars in the dataset.
- Pandas evidence: cars.sort_values("horsepower", ascending=False).head(5)
