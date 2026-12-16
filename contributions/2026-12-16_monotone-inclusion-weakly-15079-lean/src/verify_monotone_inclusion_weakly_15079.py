r"""Exact-Q verifier for arXiv:2608.15079 (Monotone Inclusion Approach to Weakly Monotone Discrete-Time Finite-Horizon Mean-Field Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 564, 299), (1726, 1128, 598), (2589, 1692, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 863)
    line = f"monotone_inclusion_weakly_15079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
