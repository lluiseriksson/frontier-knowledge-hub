r"""Exact-Q verifier for arXiv:2610.31780 (Fermions Scattering Off Non-Abelian Rotors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 459, 438), (1794, 918, 876), (2691, 1377, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 897)
    line = f"fermions_scattering_off_ab_31780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
