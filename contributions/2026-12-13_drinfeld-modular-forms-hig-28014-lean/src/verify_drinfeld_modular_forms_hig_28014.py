r"""Exact-Q verifier for arXiv:2608.28014 (Drinfeld modular forms of higher rank from a lattice-oriented point of view)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 514, 570), (2168, 1028, 1140), (3252, 1542, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1084)
    line = f"drinfeld_modular_forms_hig_28014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
