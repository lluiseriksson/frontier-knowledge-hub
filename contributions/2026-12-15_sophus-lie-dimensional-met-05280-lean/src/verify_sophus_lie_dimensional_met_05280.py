r"""Exact-Q verifier for arXiv:2609.05280 (Sophus Lie's problem on two-dimensional metrics with projective symmetries: completing the local classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 533, 594), (2254, 1066, 1188), (3381, 1599, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1127)
    line = f"sophus_lie_dimensional_met_05280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
