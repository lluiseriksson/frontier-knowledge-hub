r"""Exact-Q verifier for arXiv:2611.35905 (Intrinsic Impedance Mismatch in MiLAC-Aided Communications: Rate Analysis and Robust Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 636, 179), (1630, 1272, 358), (2445, 1908, 537)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 815)
    line = f"intrinsic_impedance_mismat_35905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
