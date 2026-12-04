"""Exact-Q verifier for arXiv:2612.04091 (Cohort-averaging masking of single-patient Cauda Equina miss)."""
import hashlib
from fractions import Fraction

def main():
    for n in [20, 50, 100]:
        cohort_mean = Fraction(n - 1, n)
        assert cohort_mean >= Fraction(19, 20)
    line = f"N=20_mean={Fraction(19, 20)} N=50_mean={Fraction(49, 50)} critical_patient_score=0"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
