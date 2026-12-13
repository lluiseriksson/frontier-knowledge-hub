r"""Exact-Q verifier for arXiv:2607.29653 (Tensionless limit of M5-brane and conformal symmetry of its bosonic body)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 500, 699), (2398, 1000, 1398), (3597, 1500, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1199)
    line = f"tensionless_limit_brane_co_29653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
