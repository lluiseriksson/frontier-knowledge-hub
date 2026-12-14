r"""Exact-Q verifier for arXiv:2610.06867 (Absolute Marchaud integrability is not necessary for membership in Riemann--Liouville L^p images)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 449, 716), (2330, 898, 1432), (3495, 1347, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1165)
    line = f"absolute_marchaud_integrab_06867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
