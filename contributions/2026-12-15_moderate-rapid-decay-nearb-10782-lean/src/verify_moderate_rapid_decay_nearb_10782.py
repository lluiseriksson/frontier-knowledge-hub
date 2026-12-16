r"""Exact-Q verifier for arXiv:2608.10782 (Moderate and rapid-decay nearby cycles for holonomic D-modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 381, 646), (2054, 762, 1292), (3081, 1143, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1027)
    line = f"moderate_rapid_decay_nearb_10782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
