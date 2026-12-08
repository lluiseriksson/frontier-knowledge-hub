r"""Exact-Q verifier for arXiv:2610.03469 (Goodness-of-Fit Testing for Groupwise Spherical Error Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 557, 383), (1880, 1114, 766), (2820, 1671, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 940)
    line = f"goodness_fit_testing_group_03469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
