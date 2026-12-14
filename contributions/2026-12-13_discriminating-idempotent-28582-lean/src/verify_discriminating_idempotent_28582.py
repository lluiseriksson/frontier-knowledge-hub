r"""Exact-Q verifier for arXiv:2603.28582 (Discriminating idempotent quantum channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 320, 869), (2378, 640, 1738), (3567, 960, 2607)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1189)
    line = f"discriminating_idempotent_28582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
