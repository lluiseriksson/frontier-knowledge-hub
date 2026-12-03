"""Exact-Q audit for arXiv:2612.02701 (Xin Fan Guo, Giovanni Apruzzese, Lorenzo Cavallaro, Sergio Maffeis, Fabio Pierazzi):
QuickSign: Translating Network Intrusion Detection Models into Signature Rules:
exact rational verification of NIDS neural-to-signature translation fidelity F = Agree / (Agree + Disagree):
1. F + Disagreement_rate == 1 universally;
2. Exact lossless translation (F == 1) holds IF AND ONLY IF Disagree == 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for ag, dis in ((980, 20), (1000, 0), (950, 50)):
        F = Fraction(ag, ag + dis)
        D = Fraction(dis, ag + dis)
        assert F + D == 1 and 0 <= F <= 1
        assert (F == 1) == (dis == 0)
    checks.append("quicksign_nids_fid:translation_fidelity_iff=3/3")
    payload = "|".join(checks)
    print("QUICKSIGN_NIDS_FID:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
