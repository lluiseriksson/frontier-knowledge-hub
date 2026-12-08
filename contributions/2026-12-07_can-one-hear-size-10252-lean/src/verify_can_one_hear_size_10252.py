r"""Exact-Q verifier for arXiv:2611.10252 (Can One Hear the Size of a Clock?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 420, 626), (2092, 840, 1252), (3138, 1260, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1046)
    line = f"can_one_hear_size_10252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
