"""Checks for the manuscript and exported moves. Python 3, standard library only."""
import contextlib
import csv
import io
from pathlib import Path
from random import Random
import re
import string

import winkler_proof as proof

ROOT = Path(__file__).resolve().parent
DIGITS = string.digits + string.ascii_lowercase + string.ascii_uppercase


def require(test, message):
    if not test:
        raise ValueError(message)


def exact(n):
    if n in (1, 6):
        return {1: 0, 6: 23}[n]
    return -(-(2 * n * n - n) // 3)


def manuscript():
    """Check all 19 certificates without using the verifier's move functions."""
    text = (ROOT / "main.tex").read_text(encoding="utf8")
    words = {}
    counts = {}
    for line in text.splitlines():
        header = re.fullmatch(r"\\cert\{(\d+)\}\{(\d+)\}", line)
        chunk = re.fullmatch(r"\\linecode\{([a-zA-Z0-9]+)\}", line)
        if header:
            n, counts_n = map(int, header.groups())
            require(n not in words, "Duplicate certificate")
            counts[n] = counts_n
            words[n] = ""
        if chunk:
            words[n] += chunk.group(1)

    bases = (set(range(2, 39, 2)) - {6}) | {11}
    require(words.keys() == bases and DIGITS in text, "Alphabet or base sizes")
    for n, word in words.items():
        require(counts[n] == len(word) == exact(n), f"Length at {n}")
        require(word.startswith(DIGITS[1:n]), f"Opening at {n}")
        a = list(range(2*n, 0, -1))
        omissions = 0
        for step, char in enumerate(word, 1):
            i = DIGITS.index(char)
            require(0 < i < n, f"Boundary at {n}, step {step}")
            j = 2*i - 1
            require(a[j] > a[j+1], "Middle pair must be inverted")
            a[j], a[j+1] = a[j+1], a[j]
            for k in (j-1, j+1):
                if a[k] > a[k+1]:
                    a[k], a[k+1] = a[k+1], a[k]
                else:
                    require(step >= n, "Incomplete opening sweep")
                    omissions += 1
        require(a == sorted(a) and omissions == 2*(n % 3 == 1), f"Ranks at {n}")
        require(word == proof.SEEDS[n], f"Source mismatch at {n}")

    require("".join(map(str, proof.SIX)) in text, "Missing six-bin witness")
    require(sum(map(len, words.values())) == 6519, "Appendix size")
    table = {}
    for line in text.splitlines():
        if line.startswith(r"\row{") and line[5].isdigit():
            cells = list(map(int, re.findall(r"\d+", line)))
            table.update(zip(cells[::2], cells[1::2]))
    require(table == {n: exact(n) for n in range(24, 40)}, "Table 1")
    print("Appendices verified, 19 words and 6,519 symbols. Table 1 verified.")


def replay(n):
    """Read the literal output from --moves. Use physical cards labelled by origin."""
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        proof.verify(n, "moves")
    state = [[i, i] for i in range(1, n+1)]
    lines = output.getvalue().splitlines()[:-1]
    require(len(lines) == exact(n), f"Wrong number of exchanges at {n}")
    for step, line in enumerate(lines, 1):
        fields = line.split()
        t, i, x, j, y = (int(fields[k]) for k in (0, 2, 4, 6, 8))
        require(t == step and 1 <= i < j <= n and j == i+1, "Invalid step")
        left, right = state[i-1], state[j-1]
        require(x in left and y in right and x != y, "Invalid cards")
        left[left.index(x)], right[right.index(y)] = y, x
    require(state == [[i, i] for i in range(n, 0, -1)], f"Goal at {n}")
    return len(lines)


def reduced(n):
    a = list(range(2*n, 0, -1))
    missing = 0
    for i, flip in proof.construct(n):
        for j, omit in ((2*i, False), (2*i-1, flip & 1), (2*i+1, flip & 2)):
            if omit:
                missing += 1
                continue
            require(a[j-1] > a[j], "Transposition increases inversions")
            a[j-1], a[j] = a[j], a[j-1]
    require(a == sorted(a) and missing == 2*(n % 3 == 1), f"Block check at {n}")


def normalization(n, word, rng):
    """Test the slot commutations and conjugation from Lemma 4."""
    cards = list(range(2*n))

    def label(card):
        return n - card//2

    before, sweep, after = [], [], []
    tracked, pos = None, 0
    for index in word:
        i = index - 1
        left, right = [2*i, 2*i+1], [2*i+2, 2*i+3]
        rng.shuffle(left)
        rng.shuffle(right)
        p = max(left, key=lambda s: (label(cards[s]), cards[s] == tracked))
        q = min(right, key=lambda s: label(cards[s]))
        if label(cards[p]) <= label(cards[q]):
            continue
        if i == pos:
            if pos == 0:
                tracked = cards[p]
            require(cards[p] == tracked, "Tracked card")
            sweep.append((p, q))
            pos += 1
        elif i < pos:
            after.append((p, q))
        else:
            before.append((p, q))
        cards[p], cards[q] = cards[q], cards[p]

    require(pos == n-1 and all(label(c) == i//2+1 for i, c in enumerate(cards)),
            "Greedy schedule")
    require(all(x[1] == y[0] for x, y in zip(sweep, sweep[1:])), "Sweep slots")
    dest = {card: i for i, card in enumerate(cards)}
    test = list(range(2*n))
    for p, q in sweep + after + [(dest[u], dest[v]) for u, v in before]:
        require(abs(p//2 - q//2) == 1, "Nonadjacent conjugation")
        test[p], test[q] = test[q], test[p]
    require(cards == test, "Permutation changed")


def main():
    manuscript()
    sizes = set(range(1, 40))
    for s in proof.SEEDS:
        sizes.update(1 + (s-1)*2**j for j in range(4))
    with (ROOT / "data/results.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    require([int(r["bins"]) for r in rows] == sorted(sizes), "CSV sizes")
    total = 0
    for row in rows:
        n = int(row["bins"])
        require(int(row["minimum"]) == exact(n), "CSV minimum")
        q = n-1
        while q and not q % 2:
            q //= 2
        require(q <= 37 and row["odd_part_n_minus_1"] == (str(q) if q else ""),
                "CSV odd part")
        total += replay(n)
        if n not in (1, 6):
            reduced(n)
    require((len(rows), max(sizes), total) == (87, 449, 879034), "Run totals")
    print(f"{len(rows)} sizes, largest {max(sizes)}, {total:,} printed exchanges verified.")
    rng = Random(123)
    tests = 0
    for n in range(2, 30):
        word = proof.SIX if n == 6 else [i for i, _ in proof.construct(n)]
        for _ in range(20):
            normalization(n, word, rng)
            tests += 1
    for n in range(2, 35):
        for _ in range(15):
            word = [rng.randrange(1, n) for _ in range(3*n*n)]
            normalization(n, word + list(range(1, n))*(2*n), rng)
            tests += 1
    print(f"{tests:,} normalization tests passed.")


if __name__ == "__main__":
    main()
