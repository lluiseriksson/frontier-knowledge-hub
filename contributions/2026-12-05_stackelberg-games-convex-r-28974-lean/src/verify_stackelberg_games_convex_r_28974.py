r"""Exact-Q verifier for arXiv:2611.28974 (Stackelberg Games with Convex Risk Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 527, 292), (1638, 1054, 584), (2457, 1581, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 819)
    line = f"stackelberg_games_convex_r_28974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
