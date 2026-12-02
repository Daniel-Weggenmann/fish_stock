# Fish stock

Practice repository for the Git exercises (Day 2) of the course
*A Primer in Scientific Programming*.

## What the program does

`fish_stock.py` simulates the fish stock in a lake:

- every year the stock grows by a fixed rate (`growth_rate`)
- then the fishing boats take a fixed number of fish (`catch_quota`)

```
stock = stock + growth_rate * stock - catch_quota
```

## How to run it

Open the folder in VS Code, open `fish_stock.py` and click the Run button.
Or in the terminal:

```
python3 fish_stock.py
```

(On Windows: `python fish_stock.py`)

## Things to try

Change the parameters at the top of the file, for example the catch quota.
Is there a quota that keeps the stock stable?
