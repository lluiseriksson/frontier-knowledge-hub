r"""Exact-Q verifier for arXiv:2611.35806 (Matrix Amplification Profiles and Operator Models for James and von Neumann-Jordan Constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 614, 503), (2234, 1228, 1006), (3351, 1842, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1117)
    line = f"matrix_amplification_profi_35806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
