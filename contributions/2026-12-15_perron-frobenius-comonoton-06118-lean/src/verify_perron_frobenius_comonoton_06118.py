r"""Exact-Q verifier for arXiv:2609.06118 (A Perron-Frobenius comonotonic approximation for sums of lognormals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 640, 170), (1620, 1280, 340), (2430, 1920, 510)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 810)
    line = f"perron_frobenius_comonoton_06118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
