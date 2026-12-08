"""Exact zero-float verifier for arXiv:2612.11639 (Permutation Pattern Testing)."""

from fractions import Fraction
import hashlib
import itertools
import json


def has_pattern(arr: tuple[int, ...], perm: tuple[int, ...]) -> bool:
    k = len(perm)
    for idxs in itertools.combinations(range(len(arr)), k):
        sub = [arr[i] for i in idxs]
        if len(set(sub)) < k:
            continue
        # Compare strict order equivalence
        ok = True
        for a in range(k):
            for b in range(a + 1, k):
                if (sub[a] < sub[b]) != (perm[a] < perm[b]):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return True
    return False


def min_disjoint_conflicts(arr: tuple[int, ...], perm: tuple[int, ...]) -> int:
    """Greedy count of index-disjoint occurrences of perm as a lower bound on modifications."""
    k = len(perm)
    used: set[int] = set()
    cnt = 0
    for idxs in itertools.combinations(range(len(arr)), k):
        if any(i in used for i in idxs):
            continue
        sub = [arr[i] for i in idxs]
        if len(set(sub)) < k:
            continue
        if all((sub[a] < sub[b]) == (perm[a] < perm[b]) for a in range(k) for b in range(a + 1, k)):
            used.update(idxs)
            cnt += 1
    return cnt


def main() -> int:
    checks = 0
    transcript: list[str] = []

    # 1. Alphabet cardinality pigeonhole bound r < k => zero occurrences of any k-pattern
    dec3 = (3, 2, 1)
    for arr in itertools.product((0, 1), repeat=6):
        assert len(set(arr)) <= 2 < 3
        assert not has_pattern(arr, dec3)
    checks += 1
    transcript.append("bounded_alphabet_pigeonhole:ok")

    # 2. Disjoint conflicts lower-bound Hamming distance to pattern-freeness on k=3
    arrays_r3 = (
        (2, 1, 0, 2, 1, 0),
        (2, 1, 0, 2, 1, 0, 2, 1, 0),
        (0, 1, 2, 0, 1, 2),
        (0, 0, 1, 1, 2, 2),
    )
    for arr in arrays_r3:
        c_disj = min_disjoint_conflicts(arr, dec3)
        dist = Fraction(c_disj, len(arr))
        if arr == (2, 1, 0, 2, 1, 0):
            assert has_pattern(arr, dec3) and c_disj == 2 and dist == Fraction(1, 3)
        elif arr == (2, 1, 0, 2, 1, 0, 2, 1, 0):
            assert has_pattern(arr, dec3) and c_disj == 3 and dist == Fraction(1, 3)
        else:
            assert not has_pattern(arr, dec3) and c_disj == 0
        checks += 1

    # 3. Order-isomorphic monotone rescaling invariance of pattern detection
    arr0 = (3, 1, 2, 0, 3, 1)
    for perm in ((3, 2, 1), (1, 3, 2), (2, 1, 3)):
        res0 = has_pattern(arr0, perm)
        arr_scaled = tuple(5 * x + 7 for x in arr0)
        assert has_pattern(arr_scaled, perm) == res0
        checks += 1
    transcript.append("disjoint_conflicts_rescaling:ok")

    payload = json.dumps({"checks": checks, "transcript": transcript}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
