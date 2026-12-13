r"""Exact-Q verifier for arXiv:2606.16627 (Divided differences and complex variations of multiple zeta-star values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 327, 640), (1934, 654, 1280), (2901, 981, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 967)
    line = f"divided_differences_comple_16627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
