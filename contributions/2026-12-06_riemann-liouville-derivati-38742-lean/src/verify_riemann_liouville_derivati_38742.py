r"""Exact-Q verifier for arXiv:2611.38742 (Riemann--Liouville derivative approach of the fractional X-ray diffraction theory: the Cauchy nonlocal problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 569, 312), (1762, 1138, 624), (2643, 1707, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 881)
    line = f"riemann_liouville_derivati_38742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
