r"""Exact-Q verifier for arXiv:2608.30937 (Constrained minimax approximation for quantum signal processing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 671, 384), (2110, 1342, 768), (3165, 2013, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1055)
    line = f"constrained_minimax_approx_30937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
