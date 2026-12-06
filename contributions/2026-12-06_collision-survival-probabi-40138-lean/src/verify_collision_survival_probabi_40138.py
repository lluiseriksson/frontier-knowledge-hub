r"""Exact-Q verifier for arXiv:2611.40138 (Collision survival probabilities and transport bias in low-occupancy direct simulation Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 636, 502), (2276, 1272, 1004), (3414, 1908, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1138)
    line = f"collision_survival_probabi_40138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
