# Sorting Pairs in Bins: Exact Values Through 39 and a Recurrence for Odd Sizes

**Krishiv Vaid** · University of Waterloo · Preprint, 25 December 2026

**Read the preprint on Hexagon Math: [hexagon:2612.07537v1](https://hexagonmath.org/2612.07537v1)**

[![Verify certificates and build paper](https://github.com/Krishiv-Vaid/winkler-pairs/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/Krishiv-Vaid/winkler-pairs/actions/workflows/verify.yml)

> **Status.** Published preprint on Hexagon Math; not peer-reviewed. Version 1 appeared on 25 December 2026 under math.CO (Combinatorics).

| Resource | Link |
| --- | --- |
| Official preprint | [hexagon:2612.07537v1](https://hexagonmath.org/2612.07537v1) |
| Zenodo archives | Preprint: [10.5281/zenodo.25618125](https://doi.org/10.5281/zenodo.25618125) · Software: [10.5281/zenodo.25618152](https://doi.org/10.5281/zenodo.25618152) |
| Manuscript | [PDF](winkler-pairs.pdf) · [LaTeX source](main.tex) |
| Verification programs | [winkler_proof.py](winkler_proof.py) · [audit.py](audit.py) |
| Verified results | [results.csv](data/results.csv) |
| Verification transcript | [verification.txt](data/verification.txt) |
| Citation metadata | [CITATION.cff](CITATION.cff) |
| Author | [ORCID 0009-0008-0402-5703](https://orcid.org/0009-0008-0402-5703) |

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
| [.github/workflows/verify.yml](../.github/workflows/verify.yml) | Automated verification and LaTeX build |
| [offline/](offline/) | Optional macOS typesetting files for an earlier PDF |

The finite upper bounds are checked by replay. The lower bound and recurrence are mathematical arguments. No claim of proof-assistant verification is made. The programs check finite cases and do not verify the full mathematical proof, which has not been independently reviewed. The discovery search was heuristic and is unnecessary for reproducing these results. The verifier includes extra words at 31, 35, 41 and 57 for cross-checking.

## Build the manuscript

With a normal TeX Live installation, run `make paper` to produce `main.pdf`. Alternatively compile `main.tex` twice with pdfLaTeX, or upload that file alone to Overleaf. The bibliography and appendix data are inline.

`main.tex` and `winkler-pairs.pdf` are the finalized files from the parent research folder. The `offline/` build files were supplied with an earlier version; their output has not been checked against these files.

The checks have been rerun on the files in this repository, and the output of `winkler_proof.py` matches the stored verification transcript exactly.

## Context and citation

The odd-size construction builds on [Ito, Teruyama and Yoshida (2012)](https://doi.org/10.2201/NiiPi.2012.9.2). [Strehler (2026), version 1](https://arxiv.org/abs/2612.11309v1) gives earlier certificates and lists 24 as the first open case in that preprint. See the manuscript for full references.

Please cite the preprint as follows. Machine-readable metadata is in [CITATION.cff](CITATION.cff).

Permanent Zenodo archives are available for the preprint ([10.5281/zenodo.25618125](https://doi.org/10.5281/zenodo.25618125)) and the software ([10.5281/zenodo.25618152](https://doi.org/10.5281/zenodo.25618152)). These DOIs always resolve to the latest archived version. An arXiv identifier will be added later.

> Vaid, Krishiv. *Sorting Pairs in Bins: Exact Values Through 39 and a Recurrence for Odd Sizes*. Hexagon Math preprint, [hexagon:2612.07537v1](https://hexagonmath.org/2612.07537v1), 25 December 2026. Not peer-reviewed.

BibTeX entry from the Hexagon record:

```bibtex
@misc{hexagon:2612.07537v1,
  title={Sorting Pairs in Bins: Exact Values Through 39 and a Recurrence for Odd Sizes},
  author={{Krishiv Vaid}},
  key={hexagon:2612.07537v1},
  howpublished={Hexagon preprint hexagon:2612.07537v1},
  year={2026},
  note={Contributor credit: Krishiv Vaid. Text origin: A mix of human-written and AI-generated. All parts of this contribution have been checked and understood by a human. Declared AI tools: OpenAI Codex},
  url={https://hexagonmath.org/2612.07537v1}
}
```

The author developed the approach, verified each theorem, proof, and finite certificate, and resolved the boundary-index ambiguity in Theorem 4.1 concerning the relabeling. ChatGPT and OpenAI Codex were used alongside the author for heuristic certificate searches, LaTeX drafting, and the Python verification scripts. This preprint has not been independently peer reviewed. No claim of publication priority is made.

## License

The software is available under the [MIT License](../LICENSE). That license covers the code only. It does not cover the manuscript, its drafts, the documentation or the standalone data files. The Hexagon record lists the license [HEX NOAI 1.0](https://hexagonmath.org/licenses/nonexclusive-distrib-no-ai-training/1.0/) for the paper.
