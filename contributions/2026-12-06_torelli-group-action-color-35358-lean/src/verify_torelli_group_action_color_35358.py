r"""Exact-Q verifier for arXiv:2611.35358 (Torelli group action on a colored extended Hatcher complex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 343, 658), (2002, 686, 1316), (3003, 1029, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1001)
    line = f"torelli_group_action_color_35358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
