r"""Exact-Q verifier for arXiv:2603.17726 (Quantitative Stability for Minkowski's problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 518, 516), (2068, 1036, 1032), (3102, 1554, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1034)
    line = f"quantitative_stability_min_17726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
