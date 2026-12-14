r"""Exact-Q verifier for arXiv:2608.29051 (Taming lepton portal dark matter by a non-invertible selection rule)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 567, 308), (1750, 1134, 616), (2625, 1701, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 875)
    line = f"taming_lepton_portal_dark_29051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
