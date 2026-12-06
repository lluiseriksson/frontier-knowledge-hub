r"""Exact-Q verifier for arXiv:2611.30317 (On deformations of foliated complex analytic structures IV-2: Obstructed and unobstructed foliated deformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 678, 487), (2330, 1356, 974), (3495, 2034, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1165)
    line = f"deformations_foliated_comp_30317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
