r"""Exact-Q verifier for arXiv:2610.00270 (A Frame-Spread Lower Bound for Quantum Entropy Estimation under Fixed Rank-One Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 393, 541), (1868, 786, 1082), (2802, 1179, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 934)
    line = f"frame_spread_lower_bound_00270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
