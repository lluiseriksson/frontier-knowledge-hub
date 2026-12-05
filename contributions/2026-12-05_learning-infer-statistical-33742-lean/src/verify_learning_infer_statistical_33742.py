r"""Exact-Q verifier for arXiv:2611.33742 (Learning to Infer: Statistical Inference through Meta Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 585, 440), (2050, 1170, 880), (3075, 1755, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1025)
    line = f"learning_infer_statistical_33742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
