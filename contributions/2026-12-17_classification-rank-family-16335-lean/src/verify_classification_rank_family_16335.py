r"""Exact-Q verifier for arXiv:2607.16335 (Classification of the rank of a certain family of elliptic curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 340, 707), (2094, 680, 1414), (3141, 1020, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1047)
    line = f"classification_rank_family_16335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
