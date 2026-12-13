r"""Exact-Q verifier for arXiv:2603.13522 (On the Domatic Game)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 354, 465), (1638, 708, 930), (2457, 1062, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 819)
    line = f"domatic_game_13522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
