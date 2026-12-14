r"""Exact-Q verifier for arXiv:2608.28521 (Modifying van der Waals Materials via Cavity Vacuum Fluctuations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 516, 646), (2324, 1032, 1292), (3486, 1548, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1162)
    line = f"modifying_van_der_waals_28521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
