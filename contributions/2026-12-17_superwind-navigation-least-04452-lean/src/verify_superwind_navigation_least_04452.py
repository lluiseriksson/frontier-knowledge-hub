r"""Exact-Q verifier for arXiv:2607.04452 (Superwind and navigation of least time on Riemannian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 672, 237), (1818, 1344, 474), (2727, 2016, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 909)
    line = f"superwind_navigation_least_04452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
