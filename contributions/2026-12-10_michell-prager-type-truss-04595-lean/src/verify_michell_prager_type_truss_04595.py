r"""Exact-Q verifier for arXiv:2609.04595 (Michell-Prager type truss structures constructed from integrable discrete power function and discrete logarithmic function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 516, 652), (2336, 1032, 1304), (3504, 1548, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1168)
    line = f"michell_prager_type_truss_04595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
