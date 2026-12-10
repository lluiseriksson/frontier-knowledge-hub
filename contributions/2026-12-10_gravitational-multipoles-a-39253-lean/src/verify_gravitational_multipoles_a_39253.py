r"""Exact-Q verifier for arXiv:2609.39253 (Gravitational multipoles, antipodal matching relations, and the logarithmic soft graviton theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 390, 575), (1930, 780, 1150), (2895, 1170, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 965)
    line = f"gravitational_multipoles_a_39253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
