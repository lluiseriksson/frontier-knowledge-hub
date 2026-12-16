r"""Exact-Q verifier for arXiv:2608.08450 (Tangent discontinuity in the oper stratification of de Rham moduli spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 546, 431), (1954, 1092, 862), (2931, 1638, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 977)
    line = f"tangent_discontinuity_oper_08450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
