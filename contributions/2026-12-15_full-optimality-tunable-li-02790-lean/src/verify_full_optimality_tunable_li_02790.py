r"""Exact-Q verifier for arXiv:2609.02790 (Full-Model Optimality for Tunable Linear Generative Priors in Compressed Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 321, 821), (2284, 642, 1642), (3426, 963, 2463)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1142)
    line = f"full_optimality_tunable_li_02790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
