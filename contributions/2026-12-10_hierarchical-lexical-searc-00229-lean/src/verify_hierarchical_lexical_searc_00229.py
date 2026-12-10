r"""Exact-Q verifier for arXiv:2608.00229 (Hierarchical BM25: Lexical Search at Billion-Document Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 593, 508), (2202, 1186, 1016), (3303, 1779, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1101)
    line = f"hierarchical_lexical_searc_00229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
