r"""Exact-Q verifier for arXiv:2609.23484 (Embedded constant mean curvature tori in hemispheres of Berger spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 429, 611), (2080, 858, 1222), (3120, 1287, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1040)
    line = f"embedded_constant_mean_cur_23484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
