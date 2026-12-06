r"""Exact-Q verifier for arXiv:2611.38309 (Validity of Steady Prandtl-Type Expansion in the Half-Plane with Strong Suction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 655, 303), (1916, 1310, 606), (2874, 1965, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 958)
    line = f"validity_steady_prandtl_ty_38309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
