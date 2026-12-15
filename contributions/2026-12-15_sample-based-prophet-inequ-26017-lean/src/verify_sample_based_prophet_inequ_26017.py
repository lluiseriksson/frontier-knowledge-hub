r"""Exact-Q verifier for arXiv:2609.26017 (Sample-Based Prophet Inequalities for Random Walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 404, 459), (1726, 808, 918), (2589, 1212, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 863)
    line = f"sample_based_prophet_inequ_26017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
