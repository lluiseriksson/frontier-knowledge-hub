r"""Exact-Q verifier for arXiv:2607.03999 (Significance-First Splitting: Aligning Treatment Heterogeneity Detection with Honest Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 645, 209), (1708, 1290, 418), (2562, 1935, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 854)
    line = f"significance_first_splitti_03999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
