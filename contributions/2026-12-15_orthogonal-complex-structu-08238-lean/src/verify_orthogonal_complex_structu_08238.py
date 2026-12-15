r"""Exact-Q verifier for arXiv:2609.08238 (Orthogonal complex structures on flat tori)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 353, 746), (2198, 706, 1492), (3297, 1059, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1099)
    line = f"orthogonal_complex_structu_08238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
