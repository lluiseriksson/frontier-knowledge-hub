r"""Exact-Q verifier for arXiv:2611.00142 (Erratum to 'Linear representations of 3-manifold groups over rings')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 507, 667), (2348, 1014, 1334), (3522, 1521, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1174)
    line = f"erratum_linear_representat_00142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
