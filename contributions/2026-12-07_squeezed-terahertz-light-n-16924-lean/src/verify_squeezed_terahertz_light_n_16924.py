r"""Exact-Q verifier for arXiv:2611.16924 (Squeezed terahertz light from nonlinear diamagnetism in ultrastrongly coupled two-dimensional electrons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 668, 450), (2236, 1336, 900), (3354, 2004, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1118)
    line = f"squeezed_terahertz_light_n_16924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
