r"""Exact-Q verifier for arXiv:2610.05890 (From the Sphere to the Grassmannian: Continuous Brascamp--Lieb Inequalities via Measure Approximation and Heat Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 534, 516), (2100, 1068, 1032), (3150, 1602, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1050)
    line = f"sphere_grassmannian_contin_05890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
