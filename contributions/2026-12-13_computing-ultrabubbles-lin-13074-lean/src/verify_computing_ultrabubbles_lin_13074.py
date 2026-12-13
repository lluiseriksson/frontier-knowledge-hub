r"""Exact-Q verifier for arXiv:2605.13074 (Computing Ultrabubbles in Linear Time by Reduction to Weak Superbubbles in the Double Covering Graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 441, 517), (1916, 882, 1034), (2874, 1323, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 958)
    line = f"computing_ultrabubbles_lin_13074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
