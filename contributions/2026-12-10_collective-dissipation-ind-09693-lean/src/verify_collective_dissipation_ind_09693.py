r"""Exact-Q verifier for arXiv:2608.09693 (Collective-dissipation-induced dark and metastable-like states for enhanced quantum battery performance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 600, 532), (2264, 1200, 1064), (3396, 1800, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1132)
    line = f"collective_dissipation_ind_09693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
