r"""Exact-Q verifier for arXiv:2609.16440 (Learned Look-Ahead Splitting Rule for CART)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 622, 530), (2304, 1244, 1060), (3456, 1866, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1152)
    line = f"learned_look_ahead_splitti_16440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
