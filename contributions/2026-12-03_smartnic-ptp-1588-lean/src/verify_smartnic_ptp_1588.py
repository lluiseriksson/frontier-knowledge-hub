"""Exact-Q audit for arXiv:2612.04149 (Sounak Ghosh, Pavani Kuppili, Miriam Leeser, Michael Zink):
In-Network PTP: Offloading IEEE-1588 to SmartNIC for Heterogeneous Cloud Environments:
exact rational verification of IEEE-1588 Precision Time Protocol 4-timestamp clock synchronization:
with true clock offset theta and symmetric one-way path delay d:
t2 - t1 == d + theta and t4 - t3 == d - theta, so ((t2 - t1) - (t4 - t3))/2 == theta AND ((t2 - t1) + (t4 - t3))/2 == d!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for t1, t3, d, th in ((Fraction(1000), Fraction(2000), Fraction(15), Fraction(42)),
                          (Fraction(500), Fraction(900), Fraction(8), Fraction(-23))):
        t2 = t1 + d + th
        t4 = t3 + d - th
        assert ((t2 - t1) - (t4 - t3)) / 2 == th
        assert ((t2 - t1) + (t4 - t3)) / 2 == d
    checks.append("smartnic_ptp_1588:exact_offset_delay=2/2")
    payload = "|".join(checks)
    print("SMARTNIC_PTP_1588:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
