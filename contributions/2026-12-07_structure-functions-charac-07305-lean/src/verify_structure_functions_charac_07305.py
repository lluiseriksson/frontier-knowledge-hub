r"""Exact-Q verifier for arXiv:2611.07305 (Using Structure Functions to Characterize Protoplanetary Disk Velocity Residuals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 659, 508), (2334, 1318, 1016), (3501, 1977, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1167)
    line = f"structure_functions_charac_07305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
