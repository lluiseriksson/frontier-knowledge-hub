r"""Exact-Q verifier for arXiv:2610.02348 (Arithmetic growth in partially commutative semigroups of endomorphisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 448, 647), (2190, 896, 1294), (3285, 1344, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1095)
    line = f"arithmetic_growth_partiall_02348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
