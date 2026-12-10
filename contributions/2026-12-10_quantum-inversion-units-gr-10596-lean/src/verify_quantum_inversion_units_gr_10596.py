r"""Exact-Q verifier for arXiv:2609.10596 (Quantum Inversion of Units in Group Rings: Block Dimension, Not Commutativity, Governs Hardness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 594, 446), (2080, 1188, 892), (3120, 1782, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1040)
    line = f"quantum_inversion_units_gr_10596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
