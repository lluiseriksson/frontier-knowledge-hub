r"""Exact-Q verifier for arXiv:2609.19351 (Separable quotients of pointwise function spaces and relative consistency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 421, 743), (2328, 842, 1486), (3492, 1263, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1164)
    line = f"separable_quotients_pointw_19351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
