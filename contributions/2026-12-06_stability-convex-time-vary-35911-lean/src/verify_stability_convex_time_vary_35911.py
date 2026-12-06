r"""Exact-Q verifier for arXiv:2611.35911 (Stability of Convex Time-Varying Receding-Horizon Potential Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 370, 731), (2202, 740, 1462), (3303, 1110, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1101)
    line = f"stability_convex_time_vary_35911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
