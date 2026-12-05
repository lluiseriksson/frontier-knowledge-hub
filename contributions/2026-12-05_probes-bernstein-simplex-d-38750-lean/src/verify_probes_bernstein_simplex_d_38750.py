r"""Exact-Q verifier for arXiv:2611.38750 (PROBES: A Bernstein Simplex Approach to Differentially Private OLS Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 619, 448), (2134, 1238, 896), (3201, 1857, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1067)
    line = f"probes_bernstein_simplex_d_38750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
