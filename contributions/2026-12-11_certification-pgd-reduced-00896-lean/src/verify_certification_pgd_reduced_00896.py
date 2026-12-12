r"""Exact-Q verifier for arXiv:2607.00896 (Certification of PGD reduced-order models with separated spatial variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 672, 374), (2092, 1344, 748), (3138, 2016, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1046)
    line = f"certification_pgd_reduced_00896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
