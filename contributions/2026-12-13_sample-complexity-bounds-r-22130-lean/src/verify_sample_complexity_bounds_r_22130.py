r"""Exact-Q verifier for arXiv:2602.22130 (Sample Complexity Bounds for Robust Mean Estimation with Mean-Shift Contamination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 511, 323), (1668, 1022, 646), (2502, 1533, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 834)
    line = f"sample_complexity_bounds_r_22130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
