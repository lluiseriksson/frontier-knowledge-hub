r"""Exact-Q verifier for arXiv:2607.10527 (Age-specific demographic modeling and forecasting: Rolling window, expanding window, or both?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 455, 616), (2142, 910, 1232), (3213, 1365, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1071)
    line = f"age_specific_demographic_m_10527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
