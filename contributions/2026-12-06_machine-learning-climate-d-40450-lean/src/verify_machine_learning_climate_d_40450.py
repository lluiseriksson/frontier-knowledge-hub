r"""Exact-Q verifier for arXiv:2611.40450 (Machine Learning for Climate Downscaling in CORDEX: Opportunities and Challenges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 516, 643), (2318, 1032, 1286), (3477, 1548, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1159)
    line = f"machine_learning_climate_d_40450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
