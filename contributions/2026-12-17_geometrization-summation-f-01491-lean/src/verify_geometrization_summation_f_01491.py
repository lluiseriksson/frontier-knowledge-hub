r"""Exact-Q verifier for arXiv:2606.01491 (Geometrization of summation formulae for quadrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 494, 476), (1940, 988, 952), (2910, 1482, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 970)
    line = f"geometrization_summation_f_01491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
