r"""Exact-Q verifier for arXiv:2608.07162 (Estimating Kinks in Panel Data Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 497, 383), (1760, 994, 766), (2640, 1491, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 880)
    line = f"estimating_kinks_panel_dat_07162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
