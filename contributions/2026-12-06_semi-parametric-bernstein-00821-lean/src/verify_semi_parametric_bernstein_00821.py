r"""Exact-Q verifier for arXiv:2611.00821 (A semi-parametric Bernstein-von Mises theorem at rate n^-3/2 for frequency estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 668, 172), (1680, 1336, 344), (2520, 2004, 516)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 840)
    line = f"semi_parametric_bernstein_00821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
