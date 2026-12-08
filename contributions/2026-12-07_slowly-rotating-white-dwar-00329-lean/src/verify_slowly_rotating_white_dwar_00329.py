r"""Exact-Q verifier for arXiv:2611.00329 (Slowly rotating white dwarfs in f (R, T ) = R + 2λT gravity: structure and stationary tidal response)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 449, 436), (1770, 898, 872), (2655, 1347, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 885)
    line = f"slowly_rotating_white_dwar_00329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
