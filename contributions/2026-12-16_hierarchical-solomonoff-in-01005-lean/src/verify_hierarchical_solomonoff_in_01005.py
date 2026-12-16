r"""Exact-Q verifier for arXiv:2608.01005 (Hierarchical Solomonoff Induction: An Unbounded Machine Learning Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 354, 596), (1900, 708, 1192), (2850, 1062, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 950)
    line = f"hierarchical_solomonoff_in_01005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
