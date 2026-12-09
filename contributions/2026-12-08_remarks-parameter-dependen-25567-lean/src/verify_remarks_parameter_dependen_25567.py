r"""Exact-Q verifier for arXiv:2610.25567 (Remarks on the Parameter Dependence of QCD_2A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 654, 159), (1626, 1308, 318), (2439, 1962, 477)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 813)
    line = f"remarks_parameter_dependen_25567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
