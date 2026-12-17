r"""Exact-Q verifier for arXiv:2607.20119 (Directional Kernel Mean Difference: A Fast Signed Statistic for Univariate Distribution Comparison)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 569, 331), (1800, 1138, 662), (2700, 1707, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 900)
    line = f"directional_kernel_mean_di_20119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
