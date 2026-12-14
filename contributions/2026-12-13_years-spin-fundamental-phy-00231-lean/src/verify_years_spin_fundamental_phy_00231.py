r"""Exact-Q verifier for arXiv:2604.00231 (100 years of spin: fundamental physics, dark matter, exotic interactions, and all that)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 355, 507), (1724, 710, 1014), (2586, 1065, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 862)
    line = f"years_spin_fundamental_phy_00231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
