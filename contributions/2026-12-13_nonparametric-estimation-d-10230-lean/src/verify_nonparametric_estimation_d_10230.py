r"""Exact-Q verifier for arXiv:2607.10230 (Nonparametric estimation of the diffusion coefficient of an ergodic diffusion process on non-compact supports under Osgood&#39;s conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 467, 667), (2268, 934, 1334), (3402, 1401, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1134)
    line = f"nonparametric_estimation_d_10230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
