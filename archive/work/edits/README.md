# Sorting Pairs in Bins: Exact Values Through 39 and a Recurrence for Odd Sizes

**Krishiv Vaid** · University of Waterloo · Preprint, 21 December 2026

[Read the paper](winkler-pairs.pdf) · [LaTeX source](main.tex) · [Verified values](data/results.csv) · [Verification transcript](data/verification.txt)

How many exchanges between neighboring bins are needed to reverse a row of pairs? Each bin starts with two copies of its index. A move exchanges one card from each of two adjacent bins.

This repository gives exact values for **every size from 1 through 39** and infinitely many larger sizes of [OEIS A013927](https://oeis.org/A013927). It contains a preprint and reproducible computational certificates. The general conjecture remains open in this work.

## Result

Write $n-1=q2^j$ with $q$ odd and $j\geq 0$. For $n\geq 2$, $q\leq37$, and $n\ne6$, the minimum is

$$a(n)=\left\lceil\frac{n(2n-1)}{3}\right\rceil.$$

The other two small cases are $a(1)=0$ and $a(6)=23$. For instance, $a(24)=376$ and $a(38)=950$. The first size outside the theorem is 40. No claim about the optimum at 40 is made.

The paper shows how to put a full left-to-right sweep first in an optimal solution. The resulting recurrence

$$a(2m-1)\leq a(m)+(2m-1)(m-1)$$

propagates equality with the lower bound. The 19 essential boundary words are printed in Appendices A and B. They represent every even size from 2 to 38 except 6, plus the size 11.

## Verify locally

Use Python 3.10 or newer. No packages, internet connection, GPU or solver are needed for verification.

```sh
python3 -O winkler_proof.py
python3 -O audit.py
```

The first command checks the six-bin exception in two ways and replays all 87 test sizes. The second reads the actual LaTeX certificates and checks the output moves, reduced expressions, CSV, table and opening sweep. Both use explicit checks that remain active with optimization enabled. Expected audit output follows.

```text
Appendices verified, 19 words and 6,519 symbols. Table 1 verified.
87 sizes, largest 449, 879,034 printed exchanges verified.
1,055 normalization tests passed.
```

To see an individual certificate, use one of these commands.

```sh
python3 winkler_proof.py 24
python3 winkler_proof.py 24 --moves
python3 winkler_proof.py 75 --moves
```

The first prints boundary indices. The other commands identify the cards by **origin**. The paper’s greedy replay instead labels by **destination**, so convert an origin $x$ to $n+1-x$. Boundary $i$ always joins bins $i$ and $i+1$. The command for 75 uses the 38-bin base.

A size with no supplied base raises an error. That says nothing about attainability of its lower bound. Large expansions use quadratic space and time in the number of bins.

## What is checked

| File | Purpose |
| --- | --- |
| [main.tex](main.tex) | Manuscript, mathematical proof and 19 printed base words |
| [winkler_proof.py](winkler_proof.py) | Self-contained verifier with 23 stored words, the six-bin witness, two exhaustive exclusions and the lift |
| [audit.py](audit.py) | Separate replay of printed exchanges and checks against the manuscript |
| [data/results.csv](data/results.csv) | All tested sizes, their minima and the odd part of $n-1$, left blank at 1 |
| [data/verification.txt](data/verification.txt) | Expected output of the default run |
| [.github/workflows/verify.yml](.github/workflows/verify.yml) | Automated verification and LaTeX build |
| [offline/](offline/) | Optional macOS typesetting files for the supplied PDF |

The finite upper bounds are checked by replay. The lower bound and recurrence are mathematical arguments. No claim of proof-assistant verification is made. The discovery search was heuristic and is unnecessary for reproducing these results. The verifier includes extra words at 31, 35, 41 and 57 for cross-checking.

## Build the manuscript

With a normal TeX Live installation, run `make paper` to produce `main.pdf`. Alternatively compile `main.tex` twice with pdfLaTeX, or upload that file alone to Overleaf. The bibliography and appendix data are inline.

The supplied [PDF](winkler-pairs.pdf) was built from the same body using Tectonic 0.17.0 with a minimal offline XeTeX format on macOS. To reproduce that layout, run `sh offline/build.sh` with Tectonic on your path and the macOS fonts STIX Two Text, STIX Two Math, Times New Roman and Menlo. The script uses a temporary directory and writes `winkler-pairs.pdf`. The standard LaTeX build has its own preamble and may paginate differently.

## Context and citation

The odd-size construction builds on [Ito, Teruyama and Yoshida (2012)](https://doi.org/10.2201/NiiPi.2012.9.2). [Strehler (2026), version 1](https://arxiv.org/abs/2612.11309v1) gives earlier certificates and lists 24 as the first open case in that preprint. See the manuscript for full references.

[Citation metadata](CITATION.cff)

> Vaid, Krishiv. *Sorting Pairs in Bins: Exact Values Through 39 and a Recurrence for Odd Sizes*. Preprint, 21 December 2026.

Under the author's direction, OpenAI Codex conducted the searches, drafted the proofs and manuscript, and wrote the verification code. This preprint has not been independently peer reviewed. No claim of publication priority is made.
