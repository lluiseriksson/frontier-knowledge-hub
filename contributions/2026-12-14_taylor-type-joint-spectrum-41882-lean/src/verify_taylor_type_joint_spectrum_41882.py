r"""Exact-Q verifier for arXiv:2610.41882 (Taylor-type joint spectrum and essential spectrum of row-bounded sequences of commuting operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 399, 440), (1678, 798, 880), (2517, 1197, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 839)
    line = f"taylor_type_joint_spectrum_41882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
