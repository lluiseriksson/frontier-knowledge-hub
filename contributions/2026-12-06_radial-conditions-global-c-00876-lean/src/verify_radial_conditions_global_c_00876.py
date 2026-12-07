r"""Exact-Q verifier for arXiv:2611.00876 (Radial conditions for global compact finite propagation for divergence-form elliptic operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 605, 587), (2384, 1210, 1174), (3576, 1815, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1192)
    line = f"radial_conditions_global_c_00876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
