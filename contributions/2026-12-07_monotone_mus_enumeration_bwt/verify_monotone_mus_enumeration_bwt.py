"""Exact zero-float verifier for arXiv:2612.07135 (Compressed MUS Enumeration)."""
import hashlib
import json


def count_occurrences(text: str, sub: str) -> int:
    cnt = 0
    m = len(sub)
    for idx in range(len(text) - m + 1):
        if text[idx : idx + m] == sub:
            cnt += 1
    return cnt


def bwt_runs(text: str) -> int:
    n = len(text)
    rotations = sorted(text[i:] + text[:i] for i in range(n))
    last_col = "".join(rot[-1] for rot in rotations)
    runs = 1
    for i in range(1, n):
        if last_col[i] != last_col[i - 1]:
            runs += 1
    return runs


def compute_R_and_D(text: str) -> tuple[list[int], list[int]]:
    """0-indexed arrays matching 1-indexed paper logic: R[i] is inclusive end index (or len(text) for sentinel)."""
    n = len(text)
    R = []
    D = []
    for i in range(n):
        d = 0
        # D_T(i) = longest prefix from i occurring >= 2 times
        for length in range(1, n - i + 1):
            if count_occurrences(text, text[i : i + length]) >= 2:
                d = length
            else:
                break
        D.append(d)
        r_val = i + d  # inclusive 0-indexed end of shortest unique substring starting at i
        assert r_val < n
        assert count_occurrences(text, text[i : r_val + 1]) == 1
        R.append(r_val)
    return D, R


def brute_force_muss(text: str) -> set[tuple[int, int]]:
    n = len(text)
    muss = set()
    for i in range(n):
        for j in range(i, n):
            sub = text[i : j + 1]
            if count_occurrences(text, sub) == 1:
                proper_left = (i + 1 > j) or count_occurrences(text, text[i + 1 : j + 1]) >= 2
                proper_right = (i > j - 1) or count_occurrences(text, text[i : j]) >= 2
                if proper_left and proper_right:
                    muss.add((i, j))
    return muss


def main() -> None:
    checks: dict[str, object] = {}

    for label, text in (("mississippi", "mississippi$"), ("abracadabra", "abracadabra$"), ("banana", "banana$")):
        n = len(text)
        r_runs = bwt_runs(text)
        D, R = compute_R_and_D(text)
        # Monotonicity lem:monotone: R(i) <= R(i+1)
        for i in range(n - 1):
            assert R[i] <= R[i + 1]
            assert D[i] <= n - 1 - i

        # Lemma lem:jump: [i .. R[i]] is a MUS iff R[i] < R[i+1] (using sentinel R[n] = inf)
        R_ext = R + [n + 100]
        jump_muss = {(i, R[i]) for i in range(n) if R_ext[i] < R_ext[i + 1]}
        exact_muss = brute_force_muss(text)
        assert jump_muss == exact_muss
        assert len(exact_muss) < 2 * r_runs

        # Verify refined constant-plateau count <= total distinct values of R
        plateaus = len(set(R))
        assert plateaus == len(exact_muss)
        checks[label] = {"n": n, "bwt_runs": r_runs, "mus_count": len(exact_muss), "R": R}

    # Explicit paper witness on "mississippi$": "sis" at 1-indexed [4..6] (0-indexed [3..5])
    assert (3, 5) in brute_force_muss("mississippi$")

    digest = hashlib.sha256(json.dumps(checks, sort_keys=True).encode()).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")


if __name__ == "__main__":
    main()
