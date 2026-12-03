"""Exact-Q audit for arXiv:2612.02037 (Simon Gravelle, David Beyer, Mariano Brito, Alexander Schlaich, Christian Holm):
Impact of reverse coarse-graining on 1H-NMR relaxation rates: Insights from a united-atom model of propane:
exact rational verification of NMR spin-lattice relaxation reciprocity T1 = 1 / R1:
faster proton relaxation rate (0 < R1_a < R1_b) strictly yields shorter relaxation time T1_b < T1_a!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for r1, r2 in ((Fraction(1, 5), Fraction(1, 2)), (Fraction(2), Fraction(5)), (Fraction(1, 10), Fraction(3, 10))):
        assert 0 < Fraction(1) / r2 < Fraction(1) / r1
    checks.append("nmr_t1_r1:relaxation_reciprocity=3/3")
    payload = "|".join(checks)
    print("NMR_T1_R1:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
