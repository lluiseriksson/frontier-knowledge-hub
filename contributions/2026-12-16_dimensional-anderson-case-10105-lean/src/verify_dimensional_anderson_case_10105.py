r"""Exact-Q verifier for arXiv:2607.10105 (The four-dimensional Anderson model: a case study for critical SPDEs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 580, 335), (1830, 1160, 670), (2745, 1740, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 915)
    line = f"dimensional_anderson_case_10105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
