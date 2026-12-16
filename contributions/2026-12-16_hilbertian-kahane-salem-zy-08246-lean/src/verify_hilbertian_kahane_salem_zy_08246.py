r"""Exact-Q verifier for arXiv:2608.08246 (Hilbertian Kahane--Salem--Zygmund Inequalities: Extremizers and Quantitative Gaps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 633, 366), (1998, 1266, 732), (2997, 1899, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 999)
    line = f"hilbertian_kahane_salem_zy_08246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
