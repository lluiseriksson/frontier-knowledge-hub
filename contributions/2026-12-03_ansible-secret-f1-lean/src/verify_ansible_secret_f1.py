"""Exact-Q audit for arXiv:2612.03789 (Matteo Grella, Willem Jonker, Andrea Continella, Luca Mariot):
Guard: Robust Detection of Hardcoded Secrets in Ansible Playbooks:
exact rational verification of the F1-score harmonic mean F1 = 2*P*R / (P + R) = 2*TP / (2*TP + FP + FN):
1. For positive precision P and recall R, min(P, R) <= F1 <= max(P, R) AND F1 <= (P + R)/2 (HM <= AM!);
2. Exact confusion-matrix identity 2*P*R/(P+R) == 2*TP / (2*TP + FP + FN)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for TP, FP, FN in ((90, 10, 5), (80, 20, 20), (50, 5, 25)):
        P = Fraction(TP, TP + FP)
        R = Fraction(TP, TP + FN)
        F1 = 2 * P * R / (P + R)
        assert F1 == Fraction(2 * TP, 2 * TP + FP + FN)
        assert min(P, R) <= F1 <= max(P, R)
        assert F1 <= (P + R) / 2
    checks.append("ansible_secret_f1:hm_am_and_confmat=3/3")
    payload = "|".join(checks)
    print("ANSIBLE_SECRET_F1:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
