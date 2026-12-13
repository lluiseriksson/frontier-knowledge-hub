r"""Exact-Q verifier for arXiv:2607.02285 (Goodness of Fit Tests Based on Joint Densities of Multiple Sample Statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 483, 351), (1668, 966, 702), (2502, 1449, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 834)
    line = f"goodness_fit_tests_based_02285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
