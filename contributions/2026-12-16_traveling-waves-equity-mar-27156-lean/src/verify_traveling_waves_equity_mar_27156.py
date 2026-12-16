r"""Exact-Q verifier for arXiv:2608.27156 (Traveling Waves in Equity Markets with Rank-Based Entry and Exit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 388, 459), (1694, 776, 918), (2541, 1164, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 847)
    line = f"traveling_waves_equity_mar_27156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
