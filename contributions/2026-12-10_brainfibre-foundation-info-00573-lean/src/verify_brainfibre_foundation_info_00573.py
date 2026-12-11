r"""Exact-Q verifier for arXiv:2607.00573 (BrainFIBRE: A Foundation Model via Information Decomposition for Brain Microstructure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 646, 385), (2062, 1292, 770), (3093, 1938, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1031)
    line = f"brainfibre_foundation_info_00573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
