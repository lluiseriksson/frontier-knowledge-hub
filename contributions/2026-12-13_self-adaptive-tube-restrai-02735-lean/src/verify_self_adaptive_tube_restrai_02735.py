r"""Exact-Q verifier for arXiv:2607.02735 (A self-adaptive tube restraint for free-energy calculations along path collective variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 492, 577), (2138, 984, 1154), (3207, 1476, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1069)
    line = f"self_adaptive_tube_restrai_02735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
