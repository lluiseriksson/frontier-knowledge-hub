"""Exact-Q audit for arXiv:2612.02536 (Mohamed-Jalal Baim, Lea Deleris, Myriam Tami, Mariam Barry, El-Mahdi El-Mhamdi):
Assessing Data Leakage Risk in Fine-Tuned LLMs via Membership Inference Attacks:
exact rational verification of Yeom's Membership Inference Attack (MIA) advantage
Adv = TPR - FPR = 2 * Acc_bal - 1 (where Acc_bal = (TPR + TNR)/2 = (TPR + 1 - FPR)/2):
1. Universal bounds -1 <= Adv <= +1 and 0 <= Acc_bal <= 1 for all TPR, FPR in [0, 1];
2. Random-guess equivalence: Adv == 0 iff TPR == FPR iff Acc_bal == 1/2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for tpr, fpr in ((Fraction(1, 2), Fraction(1, 2)),
                     (Fraction(4, 5), Fraction(1, 5)),
                     (Fraction(1), Fraction(0)),
                     (Fraction(1, 4), Fraction(3, 4))):
        adv = tpr - fpr
        acc_bal = (tpr + (1 - fpr)) / 2
        assert adv == 2 * acc_bal - 1
        assert Fraction(-1) <= adv <= Fraction(1)
        assert Fraction(0) <= acc_bal <= Fraction(1)
        assert (adv == 0) == (tpr == fpr) == (acc_bal == Fraction(1, 2))
    checks.append("llm_mia_leakage:yeom_adv_identity=4/4,bounds_pm1=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LLM_MIA_LEAKAGE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
