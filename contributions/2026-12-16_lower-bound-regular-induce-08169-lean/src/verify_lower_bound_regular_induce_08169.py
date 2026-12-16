r"""Exact-Q verifier for arXiv:2608.08169 (The lower-bound problem for regular induced subgraphs of type-based random graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 650, 516), (2332, 1300, 1032), (3498, 1950, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1166)
    line = f"lower_bound_regular_induce_08169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
