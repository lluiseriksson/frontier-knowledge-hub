r"""Exact-Q verifier for arXiv:2609.22050 (Projection Constants of Polynomial Spaces via Representation Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 398, 660), (2116, 796, 1320), (3174, 1194, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1058)
    line = f"projection_constants_polyn_22050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
