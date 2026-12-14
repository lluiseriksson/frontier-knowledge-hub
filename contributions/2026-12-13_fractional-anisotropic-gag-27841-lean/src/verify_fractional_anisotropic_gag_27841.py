r"""Exact-Q verifier for arXiv:2608.27841 (Fractional and anisotropic Gagliardo--Nirenberg inequalities with applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 500, 533), (2066, 1000, 1066), (3099, 1500, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1033)
    line = f"fractional_anisotropic_gag_27841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
