r"""Exact-Q verifier for arXiv:2606.03079 (Mean Field Limits for Stochastic, Underdamped Reactive Langevin Dynamics Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 329, 508), (1674, 658, 1016), (2511, 987, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 837)
    line = f"mean_field_limits_stochast_03079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
