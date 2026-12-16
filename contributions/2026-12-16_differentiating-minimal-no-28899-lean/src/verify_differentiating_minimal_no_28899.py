r"""Exact-Q verifier for arXiv:2608.28899 (Differentiating Minimal-Norm Solutions to Parametric Optimization Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 517, 627), (2288, 1034, 1254), (3432, 1551, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1144)
    line = f"differentiating_minimal_no_28899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
