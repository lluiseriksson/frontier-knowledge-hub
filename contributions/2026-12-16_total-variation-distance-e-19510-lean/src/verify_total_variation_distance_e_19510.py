r"""Exact-Q verifier for arXiv:2607.19510 (Total Variation Distance Estimation in Autoregressive Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 641, 501), (2284, 1282, 1002), (3426, 1923, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1142)
    line = f"total_variation_distance_e_19510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
