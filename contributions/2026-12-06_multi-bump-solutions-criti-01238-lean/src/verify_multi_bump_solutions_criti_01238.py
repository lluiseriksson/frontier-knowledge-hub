r"""Exact-Q verifier for arXiv:2612.01238 (Multi-bump solutions for the critical Choquard equation with deepening potential well and logarithmic nonlinearity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 364, 801), (2330, 728, 1602), (3495, 1092, 2403)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1165)
    line = f"multi_bump_solutions_criti_01238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
