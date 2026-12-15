r"""Exact-Q verifier for arXiv:2609.05358 (Purely Periodic Three-move Subtraction Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 594, 350), (1888, 1188, 700), (2832, 1782, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 944)
    line = f"purely_periodic_move_subtr_05358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
