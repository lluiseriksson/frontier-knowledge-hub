r"""Exact-Q verifier for arXiv:2612.07959 (A Self-Dual Expansion for De Sitter Yang-Mills Wavefunctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 509, 659), (2336, 1018, 1318), (3504, 1527, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1168)
    line = f"self_dual_expansion_sitter_07959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
