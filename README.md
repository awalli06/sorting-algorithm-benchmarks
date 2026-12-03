# Sorting Algorithm Benchmarks

Python sorting implementations and timing experiments across random and nearly sorted inputs.

## Features

- Insertion, selection, and bubble sort variants
- Quicksort and dual-pivot quicksort
- Merge sort and heapsort
- Nearly sorted input generation
- Timing plots comparing input disorder

## Run locally

```sh
python3 -m pip install -r requirements.txt
python3 good_sorts.py
python3 bad_sorts.py
```

The original scripts execute benchmark loops and write plots when run. Quadratic algorithms can take substantial time on larger inputs.

## Status and limitations

Course lab scripts preserved with their original benchmark configuration. Timing results depend on hardware and random inputs; the files are intended for study rather than as a general-purpose sorting package.

## Credits

COMPSCI 2XC3 lab work from Alhan Walli’s files, including course-derived implementations and any collaborators credited in source comments.
