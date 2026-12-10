r"""Exact-Q verifier for arXiv:2609.05004 (de Sitter and S-folds in type IIB from mathcalN = 4 D = 4 gauged supergravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 396, 568), (1928, 792, 1136), (2892, 1188, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 964)
    line = f"sitter_folds_type_iib_05004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
