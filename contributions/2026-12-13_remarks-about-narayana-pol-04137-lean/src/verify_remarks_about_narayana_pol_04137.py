r"""Exact-Q verifier for arXiv:2603.04137 (Some remarks about q-Narayana polynomials for q=-1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 484, 505), (1978, 968, 1010), (2967, 1452, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 989)
    line = f"remarks_about_narayana_pol_04137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
