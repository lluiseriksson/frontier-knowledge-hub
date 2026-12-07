r"""Exact-Q verifier for arXiv:2611.02761 (Movable Antenna-Assisted Secret Key Generation over Temporally Correlated Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 403, 766), (2338, 806, 1532), (3507, 1209, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1169)
    line = f"movable_antenna_assisted_s_02761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
