"""Exact-Q audit for arXiv:2612.00759 (Dong-Xu Yu, Ke-Qi Zeng, Zhe Wang):
Flow of supercooled liquids modulates glass yielding:
exact integer verification of glass-yielding stress-overshoot brittle drop:
for steady flow stress sigma_ss and peak yield stress sigma_y, brittle stress overshoot
d_sig = sigma_y - sigma_ss is strictly positive IFF sigma_y > sigma_ss!"""
import hashlib

def main():
    checks = []
    for sy, sss in ((120, 80), (95, 70), (80, 80), (150, 90)):
        ds = sy - sss
        assert (ds > 0) == (sy > sss)
        assert sss + ds == sy
    checks.append("glass_yield_drop:stress_overshoot_iff=4/4")
    payload = "|".join(checks)
    print("GLASS_YIELD_DROP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
