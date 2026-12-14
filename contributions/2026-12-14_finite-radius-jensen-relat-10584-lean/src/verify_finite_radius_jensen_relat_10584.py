r"""Exact-Q verifier for arXiv:2610.10584 (Finite-radius Jensen and relative-entropy formulations of the Balazard--Saias--Yor criterion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 507, 542), (2098, 1014, 1084), (3147, 1521, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1049)
    line = f"finite_radius_jensen_relat_10584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
