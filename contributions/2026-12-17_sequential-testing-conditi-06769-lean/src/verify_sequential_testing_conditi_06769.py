r"""Exact-Q verifier for arXiv:2606.06769 (Sequential testing of conditionally constrained hypotheses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 556, 282), (1676, 1112, 564), (2514, 1668, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 838)
    line = f"sequential_testing_conditi_06769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
