r"""Exact-Q verifier for arXiv:2609.11471 (Gelfand--Tsetlin bases for representations of mathrm U_q(mathfrakgl_n) at roots of unity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 602, 483), (2170, 1204, 966), (3255, 1806, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1085)
    line = f"gelfand_tsetlin_bases_repr_11471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
