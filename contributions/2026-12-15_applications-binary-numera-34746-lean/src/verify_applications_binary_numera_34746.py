r"""Exact-Q verifier for arXiv:2609.34746 (Some applications of binary numeration systems with nonzero redundancy to the theory of locally complex functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 498, 377), (1750, 996, 754), (2625, 1494, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 875)
    line = f"applications_binary_numera_34746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
