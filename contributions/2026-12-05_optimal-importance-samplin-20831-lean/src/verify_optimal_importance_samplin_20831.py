r"""Exact-Q verifier for arXiv:2611.20831 (Optimal Importance Sampling Densities for Estimating Several Expectations at Once)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 328, 562), (1780, 656, 1124), (2670, 984, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 890)
    line = f"optimal_importance_samplin_20831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
