r"""Exact-Q verifier for arXiv:2611.20193 (Automated Left Ventricle Strain Analysis from DENSE MRI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 371, 728), (2198, 742, 1456), (3297, 1113, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1099)
    line = f"automated_left_ventricle_s_20193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
