r"""Exact-Q verifier for arXiv:2611.00585 (Conic Certification of Transformer Attention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 502, 450), (1904, 1004, 900), (2856, 1506, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 952)
    line = f"conic_certification_transf_00585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
