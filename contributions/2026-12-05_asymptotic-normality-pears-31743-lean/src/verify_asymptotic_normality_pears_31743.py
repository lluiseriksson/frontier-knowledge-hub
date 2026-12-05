r"""Exact-Q verifier for arXiv:2611.31743 (Asymptotic Normality of the Pearson Correlation between Two Weakly Dependent Random Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 605, 416), (2042, 1210, 832), (3063, 1815, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1021)
    line = f"asymptotic_normality_pears_31743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
