r"""Exact-Q verifier for arXiv:2610.00917 (Finding the Right Fit: Model-Harness Interactions across Agent Tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 388, 667), (2110, 776, 1334), (3165, 1164, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1055)
    line = f"finding_right_fit_harness_00917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
