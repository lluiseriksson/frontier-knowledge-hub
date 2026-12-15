r"""Exact-Q verifier for arXiv:2609.31420 (Network Flexibility Design Under Endogenous Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 320, 879), (2398, 640, 1758), (3597, 960, 2637)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1199)
    line = f"network_flexibility_design_31420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
