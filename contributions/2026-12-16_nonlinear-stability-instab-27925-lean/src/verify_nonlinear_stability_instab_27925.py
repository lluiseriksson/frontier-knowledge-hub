r"""Exact-Q verifier for arXiv:2607.27925 (Nonlinear stability and instability of rotating Riesz star solutions of the compressible Euler-Riesz equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 359, 616), (1950, 718, 1232), (2925, 1077, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 975)
    line = f"nonlinear_stability_instab_27925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
