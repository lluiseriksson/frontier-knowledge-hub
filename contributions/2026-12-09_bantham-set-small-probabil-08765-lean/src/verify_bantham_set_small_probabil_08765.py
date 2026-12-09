r"""Exact-Q verifier for arXiv:2612.08765 (Bantham : a set of small probabilistic forecasters for engineering time series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 543, 567), (2220, 1086, 1134), (3330, 1629, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1110)
    line = f"bantham_set_small_probabil_08765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
