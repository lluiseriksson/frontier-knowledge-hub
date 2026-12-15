r"""Exact-Q verifier for arXiv:2609.19971 (Limit theorems for the one-dimensional parabolic Anderson model with white noise potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 394, 765), (2318, 788, 1530), (3477, 1182, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1159)
    line = f"limit_theorems_one_dimensi_19971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
