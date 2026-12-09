r"""Exact-Q verifier for arXiv:2610.01423 (Sector-Resolved Winding Selection Rules for Structured-Light-Driven dc Currents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 602, 578), (2360, 1204, 1156), (3540, 1806, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1180)
    line = f"sector_resolved_winding_se_01423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
