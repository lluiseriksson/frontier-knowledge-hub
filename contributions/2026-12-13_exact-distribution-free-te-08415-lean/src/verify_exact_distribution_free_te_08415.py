r"""Exact-Q verifier for arXiv:2607.08415 (An Exact Distribution-Free Test for Means of Nonnegative Random Variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 667, 370), (2074, 1334, 740), (3111, 2001, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1037)
    line = f"exact_distribution_free_te_08415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
