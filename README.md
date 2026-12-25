# Sorting Pairs in Bins: Exact Values Through 39 and a Recurrence for Odd Sizes

**Krishiv Vaid** · University of Waterloo · Preprint, 25 December 2026

**Read the preprint on Hexagon Math: [hexagon:2612.07537v1](https://hexagonmath.org/2612.07537v1)**

[![Verify certificates and build paper](https://github.com/Krishiv-Vaid/winkler-pairs/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/Krishiv-Vaid/winkler-pairs/actions/workflows/verify.yml)

> **Status.** Published preprint on Hexagon Math; not peer-reviewed. Version 1 appeared on 25 December 2026 under math.CO (Combinatorics).

| Resource | Link |
| --- | --- |
| Official preprint | [hexagon:2612.07537v1](https://hexagonmath.org/2612.07537v1) |
| Zenodo archives | Preprint: [10.5281/zenodo.25618125](https://doi.org/10.5281/zenodo.25618125) · Software: [10.5281/zenodo.25618152](https://doi.org/10.5281/zenodo.25618152) |
| Manuscript | [PDF](winkler-pairs/winkler-pairs.pdf) · [LaTeX source](winkler-pairs/main.tex) |
| Verification programs | [winkler_proof.py](winkler-pairs/winkler_proof.py) · [audit.py](winkler-pairs/audit.py) |
| Verified results | [results.csv](winkler-pairs/data/results.csv) |
| Verification transcript | [verification.txt](winkler-pairs/data/verification.txt) |
| Citation metadata | [CITATION.cff](CITATION.cff) |
| Author | [ORCID 0009-0008-0402-5703](https://orcid.org/0009-0008-0402-5703) |

This repository contains the manuscript, computational source code, verification certificates, and supporting computational records.

The current manuscript is in [winkler-pairs/](winkler-pairs/). The archive preserves historical programs and drafts.

## Verify the paper

In the folder containing this README, run the following with Python 3.10 or newer:

```sh
python3 verify.py
```

On Windows, use `py -3 verify.py`. The launcher runs the original checks with assertions enabled. Verification needs only the Python standard library. A successful run ends with `All checks passed.`

| Location | Purpose |
| --- | --- |
| [winkler-pairs](winkler-pairs/README.md) | Current paper, LaTeX, certificate data, verification code, Makefile, and offline build. See its README for details. |
| [winkler_proof.py](winkler-pairs/winkler_proof.py) | Replays the certificates, checks the six-bin case and constructs larger examples. |
| [audit.py](winkler-pairs/audit.py) | Checks the manuscript's words, table, move counts, reduced expressions and opening sweep. |
| [test.py](archive/work/edits/test.py) | Checks the conjugation identity in all 24 local orders and 14,850 boundary cases. |
| [extra.py](archive/work/revision/extra.py) | Tests the slot formulas, ceiling identity and greedy threshold transitions. |
| [archive/work](archive/work/) | Original search programs, data files, candidate words, experimental branches, and code fragments. |
| [archive/outputs](archive/outputs/) | Earlier Python programs and repository notes. |
| [verify.yml](.github/workflows/verify.yml) | GitHub Actions workflow that repeats the main checks and compiles the manuscript. |
| [SHA256SUMS](SHA256SUMS) | File checksums for this distribution. |

The audit covers 87 sizes and 879,034 moves. These computations check finite examples. The manuscript supplies the mathematical argument for the infinite families.

The programs check finite cases by computation. They do not verify the full mathematical proof. The lower bound, the opening-sweep lemma and the general recurrence are written arguments in the manuscript, and they have been neither formally verified nor independently reviewed.

## Run a small discovery search

This optional example requires a C++17 compiler and Python. From the extracted folder, use a macOS or Linux shell.

```sh
cd archive/work
c++ -std=c++17 -O2 fast.cpp -o fast
./fast 100000 1 < data8 > example8.txt
python3 extract.py 8 lib8 example8.txt
```

The last line should be `VERIFIED 8 40`. The search reads stored intermediate states from `data8`. The Python script reconstructs a full solution using `lib8`. Keep assertions enabled. The search programs have fixed storage limits and expect specific input formats. Finding no candidate in a limited search does not prove impossibility.

## Historical files

The archive preserves the original relative paths, including intermediate data, discarded experiments, and older drafts. The 12 standalone C++ sources compile separately. The additional file `end.cpp` is a shared source fragment. The shell script `runshape.sh` illustrates how the shape generator and search were combined. Some experiments depend on earlier outputs, specific working directories or command-line arguments. Use a disposable copy for experiments because some scripts overwrite files. No full rerun of the exploratory search is required for verification.

For the current typesetting instructions, see [the paper README](winkler-pairs/README.md). The historical folders `archive/work/revision`, `archive/work/edits` and `archive/work/typeset` preserve editing and PDF tests. Their optional tools include Tectonic, Poppler, Swift with macOS PDFKit and AppKit, Pillow, pdfplumber, pypdf and pypdfium2. Historical build scripts target earlier layouts and may expect generated images or a working copy of the paper. Use the current build scripts inside `winkler-pairs` for the released paper.

This distribution includes saved project source and text data. It omits compiled binaries, caches, duplicate extraction folders, page screenshots, and external software installations.

## Citation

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

Machine-readable metadata is in [CITATION.cff](CITATION.cff).

Permanent Zenodo archives are available for the preprint ([10.5281/zenodo.25618125](https://doi.org/10.5281/zenodo.25618125)) and the software ([10.5281/zenodo.25618152](https://doi.org/10.5281/zenodo.25618152)). These DOIs always resolve to the latest archived version. An arXiv identifier will be added later.

## License

The software is available under the [MIT License](LICENSE). That license covers the code only. It does not cover the manuscript, its drafts, the documentation or the standalone data files. The Hexagon record lists the license [HEX NOAI 1.0](https://hexagonmath.org/licenses/nonexclusive-distrib-no-ai-training/1.0/) for the paper.
