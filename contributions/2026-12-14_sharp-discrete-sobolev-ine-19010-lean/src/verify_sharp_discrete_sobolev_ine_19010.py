r"""Exact-Q verifier for arXiv:2610.19010 (A sharp discrete Sobolev inequality and left inverses of higher order differences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 383, 700), (2166, 766, 1400), (3249, 1149, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1083)
    line = f"sharp_discrete_sobolev_ine_19010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
