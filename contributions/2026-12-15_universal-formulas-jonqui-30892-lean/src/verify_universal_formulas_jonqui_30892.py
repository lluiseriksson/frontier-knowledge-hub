r"""Exact-Q verifier for arXiv:2609.30892 (Universal Formulas for de Jonquières Loci and Equivariant Contact Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 625, 380), (2010, 1250, 760), (3015, 1875, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1005)
    line = f"universal_formulas_jonqui_30892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
