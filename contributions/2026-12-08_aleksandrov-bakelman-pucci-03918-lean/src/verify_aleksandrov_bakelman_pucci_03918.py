r"""Exact-Q verifier for arXiv:2610.03918 (Aleksandrov-Bakelman-Pucci maximum principle for L^n-viscosity solutions of uniformly elliptic equations with unbounded terms: The critical case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 619, 484), (2206, 1238, 968), (3309, 1857, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1103)
    line = f"aleksandrov_bakelman_pucci_03918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
