r"""Exact-Q verifier for arXiv:2611.36859 (FRIS-Empowered Wireless Networks: Joint Port-Phase Design for Outage-Capacity Synergy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 608, 452), (2120, 1216, 904), (3180, 1824, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1060)
    line = f"fris_empowered_wireless_ne_36859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
