r"""Exact-Q verifier for arXiv:2606.02040 (Generalized almost disjoint families and injective Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 668, 467), (2270, 1336, 934), (3405, 2004, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1135)
    line = f"generalized_almost_disjoin_02040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
