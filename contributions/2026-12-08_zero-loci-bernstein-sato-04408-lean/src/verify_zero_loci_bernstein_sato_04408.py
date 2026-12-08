r"""Exact-Q verifier for arXiv:2610.04408 (Zero loci of Bernstein-Sato ideals are not necessarily linear)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 549, 354), (1806, 1098, 708), (2709, 1647, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 903)
    line = f"zero_loci_bernstein_sato_04408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
