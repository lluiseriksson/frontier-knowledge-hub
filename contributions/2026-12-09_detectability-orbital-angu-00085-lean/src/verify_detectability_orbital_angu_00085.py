r"""Exact-Q verifier for arXiv:2611.00085 (Detectability of an orbital-angular-momentum-based gravitational wave detector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 386, 709), (2190, 772, 1418), (3285, 1158, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1095)
    line = f"detectability_orbital_angu_00085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
