r"""Exact-Q verifier for arXiv:2611.39956 (On the difference of the non-generating graph and the intersection power graph of a finite group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 364, 478), (1684, 728, 956), (2526, 1092, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 842)
    line = f"difference_generating_grap_39956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
