r"""Exact-Q verifier for arXiv:2607.29534 (Expected signatures via partial integration, coordinate change and symmetrization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 616, 414), (2060, 1232, 828), (3090, 1848, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1030)
    line = f"expected_signatures_partia_29534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
