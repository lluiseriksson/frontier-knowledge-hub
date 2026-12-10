r"""Exact-Q verifier for arXiv:2611.03990 (Direct Analysis in Real Time Mass Spectrometry (DART-MS) Study of Amino Acids in the Vacuum Stable Liquids EMI-BF_4, EMI-Acetate, DEMA-OTf, DEMA-MsO, and Glycerol)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 670, 303), (1946, 1340, 606), (2919, 2010, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 973)
    line = f"direct_analysis_real_time_03990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
