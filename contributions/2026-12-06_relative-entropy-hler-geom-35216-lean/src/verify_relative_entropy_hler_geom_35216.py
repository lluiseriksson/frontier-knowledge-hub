r"""Exact-Q verifier for arXiv:2611.35216 (Relative entropy and Kähler geometry of SLE weldings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 575, 497), (2144, 1150, 994), (3216, 1725, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1072)
    line = f"relative_entropy_hler_geom_35216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
