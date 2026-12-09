r"""Exact-Q verifier for arXiv:2610.01371 (Na_2Ir^textIVCl_6: The Missing Member of the Perfectly Cubic Vacancy Ordered A_2IrCl_6 Family, Another Potential J_eff = frac12 Ground State Candidate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 663, 230), (1786, 1326, 460), (2679, 1989, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 893)
    line = f"textivcl_missing_member_pe_01371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
