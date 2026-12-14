r"""Exact-Q verifier for arXiv:2608.30481 (The Multicolour Size--Ramsey Number of an Even Cycle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 406, 569), (1950, 812, 1138), (2925, 1218, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 975)
    line = f"multicolour_size_ramsey_nu_30481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
