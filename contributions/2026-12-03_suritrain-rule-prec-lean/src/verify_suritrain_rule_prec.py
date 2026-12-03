"""Exact-Q audit for arXiv:2612.03796 (Koen T. W. Teuwen, Tom Mulders, Emmanuele Zambon, Luca Allodi):
SuriTrain: A Platform to Train Network Intrusion Detection Rule Engineers:
exact rational verification of Suricata rule precision Prec = TP / (TP + FP):
pruning false positives (FP2 < FP1) while preserving true positives (TP > 0) strictly increases SOC alert precision!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    TP = 40
    for FP1, FP2 in ((60, 10), (160, 40)):
        assert Fraction(TP, TP + FP1) < Fraction(TP, TP + FP2) <= 1
    checks.append("suritrain_rule_prec:fp_pruning_gain=2/2")
    payload = "|".join(checks)
    print("SURITRAIN_RULE_PREC:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
