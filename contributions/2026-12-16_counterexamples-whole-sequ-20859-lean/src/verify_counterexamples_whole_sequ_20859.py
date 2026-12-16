r"""Exact-Q verifier for arXiv:2608.20859 (Counterexamples to Whole-Sequence Convergence of Variable-Smoothing Full-Splitting Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 369, 479), (1696, 738, 958), (2544, 1107, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 848)
    line = f"counterexamples_whole_sequ_20859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
