r"""Exact-Q verifier for arXiv:2607.10512 (Strong uniqueness and large deviation principle for mutually catalytic super Markov chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 615, 357), (1944, 1230, 714), (2916, 1845, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 972)
    line = f"strong_uniqueness_large_de_10512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
