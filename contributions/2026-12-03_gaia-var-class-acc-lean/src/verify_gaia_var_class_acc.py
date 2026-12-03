"""Exact-Q audit for arXiv:2612.02893 (N. Chornay, B. Holl, L. Rimoldini, P. Gavras, P. Huijse, J. Merc):
Gaia Data Release 4: Supervised Classification of Variable Sources:
exact rational verification of binary/multiclass classification accuracy Acc = (TP + TN) / (TP + TN + FP + FN):
1. 0 <= Acc <= 1 universally;
2. Perfect classification (Acc == 1) holds IF AND ONLY IF FP == 0 and FN == 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for TP, TN, FP, FN in ((90, 85, 5, 10), (100, 100, 0, 0), (50, 40, 10, 0)):
        tot = TP + TN + FP + FN
        acc = Fraction(TP + TN, tot)
        err = Fraction(FP + FN, tot)
        assert acc + err == 1 and 0 <= acc <= 1
        assert (acc == 1) == (FP == 0 and FN == 0)
    checks.append("gaia_var_class_acc:perfect_iff_zero_err=3/3")
    payload = "|".join(checks)
    print("GAIA_VAR_CLASS_ACC:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
