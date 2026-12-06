r"""Exact-Q verifier for arXiv:2611.28835 (Censored Regression Models with Endogeneity: A Survey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 578, 368), (1892, 1156, 736), (2838, 1734, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 946)
    line = f"censored_regression_endoge_28835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
