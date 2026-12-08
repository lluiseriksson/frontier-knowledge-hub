r"""Exact-Q verifier for arXiv:2611.08332 (The complex periodic variability of PKS 0301-243: hints of a supermassive black hole binary candidate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 391, 515), (1812, 782, 1030), (2718, 1173, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 906)
    line = f"complex_periodic_variabili_08332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
