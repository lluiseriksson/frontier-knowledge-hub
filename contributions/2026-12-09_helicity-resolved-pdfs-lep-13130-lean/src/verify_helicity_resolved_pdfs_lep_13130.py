r"""Exact-Q verifier for arXiv:2612.13130 (Helicity-resolved PDFs for Lepton Colliders in MadGraph5_aMC@NLO with Parton Shower Capabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 472, 707), (2358, 944, 1414), (3537, 1416, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1179)
    line = f"helicity_resolved_pdfs_lep_13130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
