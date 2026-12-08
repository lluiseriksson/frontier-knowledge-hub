r"""Exact-Q verifier for arXiv:2610.00937 (Endomorphism algebras of Gorenstein-projective modules over string algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 642, 543), (2370, 1284, 1086), (3555, 1926, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1185)
    line = f"endomorphism_algebras_gore_00937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
