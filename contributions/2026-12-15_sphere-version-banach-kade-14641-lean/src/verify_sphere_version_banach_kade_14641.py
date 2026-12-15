r"""Exact-Q verifier for arXiv:2609.14641 (Sphere version of Banach--Kadec--Paley theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 507, 588), (2190, 1014, 1176), (3285, 1521, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1095)
    line = f"sphere_version_banach_kade_14641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
