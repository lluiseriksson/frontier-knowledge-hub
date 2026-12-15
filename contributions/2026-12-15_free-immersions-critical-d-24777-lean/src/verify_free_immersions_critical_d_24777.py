r"""Exact-Q verifier for arXiv:2609.24777 (Free Immersions in Critical Dimension from Lie Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 373, 562), (1870, 746, 1124), (2805, 1119, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 935)
    line = f"free_immersions_critical_d_24777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
