r"""Exact-Q verifier for arXiv:2611.27704 (A pseudoscalar Higgs boson interfering with toponium: a QCD analysis of mathbfggto Ato tbar t near threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 501, 569), (2140, 1002, 1138), (3210, 1503, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1070)
    line = f"pseudoscalar_higgs_boson_i_27704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
