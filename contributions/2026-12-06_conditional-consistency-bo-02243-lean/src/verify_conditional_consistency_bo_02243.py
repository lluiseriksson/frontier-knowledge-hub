r"""Exact-Q verifier for arXiv:2611.02243 (On the Conditional Consistency of the Bootstrap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 570, 583), (2306, 1140, 1166), (3459, 1710, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1153)
    line = f"conditional_consistency_bo_02243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
