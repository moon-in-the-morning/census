#!/usr/bin/env python3
"""Draw two random individuals weighted by recent U.S. population data.

Stateless: every run is an independent draw from the distributions below.
Nothing is saved between runs.

Sources:
  - Race:             U.S. Census Bureau, 2020 Census / recent ACS estimates
  - Hispanic origin:  U.S. Census Bureau ACS (ethnicity is asked separately
                      from race on the census)

Motivating studies (see README.md for their findings, a disclaimer on
Python's pseudorandom generation, and how this simulation differs from them):
  - Lewontin (1972), "The Apportionment of Human Diversity"
  - Meyer & McIntosh's Diversity Index (USA TODAY 1991; adopted by the
    U.S. Census Bureau, which reported 61.1% for the 2020 Census)
"""

import random

# Race alone (2020 Census, total population)
RACE = {
    "White": 61.6,
    "Black or African American": 12.4,
    "Asian": 6.0,
    "American Indian / Alaska Native": 1.1,
    "Native Hawaiian / Pacific Islander": 0.2,
    "Some other race": 8.4,
    "Two or more races": 10.2,
}

# Census ethnicity question (separate from race)
ETHNICITY = {
    "Hispanic or Latino": 19.5,
    "Not Hispanic or Latino": 80.5,
}

def draw(dist: dict) -> str:
    return random.choices(list(dist), weights=list(dist.values()), k=1)[0]


def person() -> dict:
    return {
        "Ethnicity": draw(ETHNICITY),
        "Race": draw(RACE),
    }


if __name__ == "__main__":
    for n in (1, 2):
        p = person()
        print(f"Individual {n}")
        for field, value in p.items():
            print(f"  {field:<10} {value}")
        print()
