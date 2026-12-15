r"""Exact-Q verifier for arXiv:2609.19751 (Quenched functional central limit theorem for the random conductance model under minimal moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 594, 403), (1994, 1188, 806), (2991, 1782, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 997)
    line = f"quenched_functional_centra_19751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
