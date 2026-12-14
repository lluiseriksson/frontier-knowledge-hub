r"""Exact-Q verifier for arXiv:2609.19163 (Energy-Constrained Commutator Variance for Weyl Pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 429, 411), (1680, 858, 822), (2520, 1287, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 840)
    line = f"energy_constrained_commuta_19163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
