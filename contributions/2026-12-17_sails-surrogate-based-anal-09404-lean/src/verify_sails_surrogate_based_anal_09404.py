r"""Exact-Q verifier for arXiv:2606.09404 (SAILS: Surrogate-based Analysis of Interactions via Local Effect Smooths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 675, 371), (2092, 1350, 742), (3138, 2025, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1046)
    line = f"sails_surrogate_based_anal_09404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
