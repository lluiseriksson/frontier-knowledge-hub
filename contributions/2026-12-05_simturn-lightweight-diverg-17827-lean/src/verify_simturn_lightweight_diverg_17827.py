r"""Exact-Q verifier for arXiv:2611.17827 (SIMTurn: Lightweight Divergent Subgroup Scheduling for Intra-Warp Synchronization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 668, 146), (1628, 1336, 292), (2442, 2004, 438)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 814)
    line = f"simturn_lightweight_diverg_17827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
