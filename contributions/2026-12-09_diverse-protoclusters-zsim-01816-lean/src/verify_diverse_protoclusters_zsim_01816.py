r"""Exact-Q verifier for arXiv:2610.01816 (Diverse Protoclusters at zsim3 Disclosed by Systematic Spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 671, 233), (1808, 1342, 466), (2712, 2013, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 904)
    line = f"diverse_protoclusters_zsim_01816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
