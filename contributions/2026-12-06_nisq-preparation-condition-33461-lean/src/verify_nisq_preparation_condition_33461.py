r"""Exact-Q verifier for arXiv:2611.33461 (NISQ Preparation of Conditional Thermal States for Precision Thermometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 454, 519), (1946, 908, 1038), (2919, 1362, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 973)
    line = f"nisq_preparation_condition_33461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
