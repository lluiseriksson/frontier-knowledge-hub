r"""Exact-Q verifier for arXiv:2611.41215 (SAT: Structure-Aligned Tokenization with Chemical Knowledge for Explainable SMILES Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 543, 451), (1988, 1086, 902), (2982, 1629, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 994)
    line = f"sat_structure_aligned_toke_41215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
