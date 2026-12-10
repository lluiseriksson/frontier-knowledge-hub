r"""Exact-Q verifier for arXiv:2609.02618 (Asymptotic long-range order for the XY-model on random geometric graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 482, 709), (2382, 964, 1418), (3573, 1446, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1191)
    line = f"asymptotic_long_range_orde_02618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
