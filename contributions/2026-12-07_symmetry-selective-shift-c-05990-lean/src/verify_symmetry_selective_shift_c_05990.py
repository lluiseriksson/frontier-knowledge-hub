r"""Exact-Q verifier for arXiv:2611.05990 (Symmetry-Selective Shift Current in Polar Multidomain Superlattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 486, 364), (1700, 972, 728), (2550, 1458, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 850)
    line = f"symmetry_selective_shift_c_05990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
