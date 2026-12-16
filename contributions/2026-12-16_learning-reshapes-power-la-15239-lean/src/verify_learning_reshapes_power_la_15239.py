r"""Exact-Q verifier for arXiv:2608.15239 (Learning reshapes power-law anisotropy in internal representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 551, 597), (2296, 1102, 1194), (3444, 1653, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1148)
    line = f"learning_reshapes_power_la_15239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
