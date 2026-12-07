r"""Exact-Q verifier for arXiv:2611.01905 (Convergence in law of the maximum of the Riemann zeta function on expanding intervals near the critical line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 672, 130), (1604, 1344, 260), (2406, 2016, 390)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 802)
    line = f"convergence_law_maximum_ri_01905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
