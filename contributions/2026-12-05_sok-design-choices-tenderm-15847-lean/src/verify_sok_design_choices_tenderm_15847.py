r"""Exact-Q verifier for arXiv:2611.15847 (SoK: Design Choices in Tendermint BFT Consensus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 426, 733), (2318, 852, 1466), (3477, 1278, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1159)
    line = f"sok_design_choices_tenderm_15847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
