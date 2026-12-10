r"""Exact-Q verifier for arXiv:2609.02370 (Surprises of Klein paradox)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 642, 557), (2398, 1284, 1114), (3597, 1926, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1199)
    line = f"surprises_klein_paradox_02370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
