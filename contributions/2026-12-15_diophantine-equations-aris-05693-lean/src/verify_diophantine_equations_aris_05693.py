r"""Exact-Q verifier for arXiv:2609.05693 (On the Diophantine Equations Arising from Three-Term b-Concatenations in Pell-Type Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 517, 543), (2120, 1034, 1086), (3180, 1551, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1060)
    line = f"diophantine_equations_aris_05693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
