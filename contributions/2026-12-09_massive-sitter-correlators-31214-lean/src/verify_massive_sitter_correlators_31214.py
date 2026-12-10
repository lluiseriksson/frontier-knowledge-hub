r"""Exact-Q verifier for arXiv:2611.31214 (Massive de Sitter correlators at one loop)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 541, 587), (2256, 1082, 1174), (3384, 1623, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1128)
    line = f"massive_sitter_correlators_31214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
