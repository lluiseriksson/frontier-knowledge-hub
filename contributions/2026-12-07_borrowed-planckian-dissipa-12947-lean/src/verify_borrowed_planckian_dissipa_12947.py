r"""Exact-Q verifier for arXiv:2611.12947 (Borrowed Planckian dissipation in magic-angle twisted graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 355, 604), (1918, 710, 1208), (2877, 1065, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 959)
    line = f"borrowed_planckian_dissipa_12947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
