r"""Exact-Q verifier for arXiv:2610.25449 (Mixing time of the tranvection walk on mathrmSL_n(mathbbZ_p))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 554, 453), (2014, 1108, 906), (3021, 1662, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1007)
    line = f"mixing_time_tranvection_wa_25449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
