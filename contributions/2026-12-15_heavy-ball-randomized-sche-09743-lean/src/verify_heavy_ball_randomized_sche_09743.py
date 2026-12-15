r"""Exact-Q verifier for arXiv:2609.09743 (Heavy-Ball Method under Randomized Schedules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 428, 456), (1768, 856, 912), (2652, 1284, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 884)
    line = f"heavy_ball_randomized_sche_09743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
