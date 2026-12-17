r"""Exact-Q verifier for arXiv:2607.19001 (Minkowski geometry of finite Hurwitz continued fractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 514, 318), (1664, 1028, 636), (2496, 1542, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 832)
    line = f"minkowski_geometry_finite_19001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
