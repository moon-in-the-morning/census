# census_pair

A small Python script that randomly draws two individuals from a pool weighted
by recent U.S. Census data and displays each one's ethnicity and race. Every
run is an independent draw; nothing is stored between runs.

```
python3 census_pair.py
```

The point of the script is to let anyone *see* the kind of random-pairing
thought experiment that sits underneath two well-known findings about human
diversity. Run it a dozen times and watch how often the two individuals match
or differ — that repeated experience is the intuition both studies formalize.

## The two studies

**1. Lewontin (1972), "The Apportionment of Human Diversity."**
Richard Lewontin, *Evolutionary Biology*, vol. 6, pp. 381–398 (Springer —
paywalled; widely summarized in open-access secondary literature). Lewontin
measured genetic variation across blood-group and protein markers and
partitioned it by level: about **85%** of human genetic variation exists
*within* any single population, about 8% between populations of the same
"race," and only about **6%** between the racial groups themselves. His
conclusion: two randomly selected people from the *same* racial group are,
on average, nearly as genetically different from each other as two people
drawn from *different* racial groups, so racial classification carries
"virtually no genetic or taxonomic significance."

**2. The Diversity Index (Meyer & McIntosh 1991; U.S. Census Bureau 2021).**
Developed by Philip Meyer and Shawn McIntosh for USA TODAY and later adopted
by the Census Bureau itself (open access:
https://www.census.gov/library/stories/2021/08/2020-united-states-population-more-racially-ethnically-diverse-than-2010.html).
The index asks exactly what this script performs: *if you choose two people
at random from the U.S. population, what is the probability they belong to
different race and ethnicity groups?* For the 2020 Census the answer was
**61.1%**, up from 54.9% in 2010 — the formal statement that the United
States has grown more racially and ethnically diverse.

## Disclaimer: how Python "randomness" works, and its limits

Python's `random` module is a **pseudorandom number generator** (the Mersenne
Twister algorithm). It is a deterministic formula that starts from a seed
taken from the operating system and then produces a sequence of numbers that
*behaves* statistically like chance. It is not true physical randomness, and
it is not suitable for cryptography. For a demonstration like this one it is
more than adequate: over many runs, the frequencies of each category will
converge on the census percentages supplied to it.

Two built-in limitations matter here:

- **The draws are independent samples from a distribution, not picks from a
  roster.** There is no file of 331 million actual people. Each "individual"
  is generated fresh from the national percentages, so the same profile can
  appear twice, and small-population categories will appear almost exactly at
  their listed rate rather than with the lumpiness of real communities.
- **Ethnicity and race are drawn independently of each other.** In the real
  census they are correlated — for example, Hispanic respondents select
  "Some other race" far more often than non-Hispanic respondents do. This
  script's pairings of ethnicity with race will therefore occur in
  combinations the real population exhibits much more rarely, and vice versa.

## How this generator differs from the studies themselves

- **Lewontin never sampled census categories at all.** He measured gene
  frequencies (blood groups, serum proteins, enzymes) in sampled populations
  and partitioned the *variance*. This script uses self-reported census
  identity categories, which are social classifications, not genetic ones.
  It can illustrate the *shape* of his question — pick two people, ask how
  they differ — but it cannot reproduce his finding, which lives at the level
  of genes, not checkboxes.
- **The Diversity Index is computed, not simulated.** The Census Bureau does
  not run random draws; it calculates the probability directly from the full
  population counts (1 minus the sum of each group's squared share). This
  script is a Monte Carlo version of the same quantity: run it enough times,
  count how often the pair differs, and the fraction will approach the
  published 61.1% — but any finite number of runs will wobble around that
  value rather than equal it.
- **Scale.** Both studies rest on complete enumerations or large samples.
  A single run here is n = 2. Nothing about any one pair is evidence of
  anything; only the long-run frequencies carry the meaning.
