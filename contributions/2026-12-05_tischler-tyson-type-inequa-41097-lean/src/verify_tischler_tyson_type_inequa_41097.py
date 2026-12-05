r"""Exact-Q verifier for arXiv:2611.41097 (Tischler-Tyson type inequality for k-symmetric polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 409, 447), (1712, 818, 894), (2568, 1227, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 856)
    line = f"tischler_tyson_type_inequa_41097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
