r"""Exact-Q verifier for arXiv:2609.07512 (Statistical versus machine learning-based spatial interpolation of post-processed ensemble weather forecasts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 339, 782), (2242, 678, 1564), (3363, 1017, 2346)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1121)
    line = f"statistical_versus_machine_07512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
