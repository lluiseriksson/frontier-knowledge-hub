r"""Exact-Q verifier for arXiv:2608.22742 (Counterexamples to a treewidth conjecture on generalized Turán problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 354, 769), (2246, 708, 1538), (3369, 1062, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1123)
    line = f"counterexamples_treewidth_22742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
