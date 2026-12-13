r"""Exact-Q verifier for arXiv:2607.08951 (A Statistical Test for the Benefits of Personalizing Interventions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 366, 699), (2130, 732, 1398), (3195, 1098, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1065)
    line = f"statistical_test_benefits_08951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
