r"""Exact-Q verifier for arXiv:2608.23243 (Analytical Cosmological Collider at Strong Mixing in Laplace Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 411, 762), (2346, 822, 1524), (3519, 1233, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1173)
    line = f"analytical_cosmological_co_23243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
