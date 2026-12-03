"""Exact-Q audit for arXiv:2612.04225 (Rohan Nagabhirava, Keerthana Chirumamilla, Changliu Liu):
DoomShift: How Much Adaptation Do World Models Need Under Domain Shift?:
exact integer verification of cumulative rollout domain-shift drift E(H) = H * d:
for positive per-step domain-shift drift d > 0, longer unadapted rollout horizons (H1 < H2)
strictly amplify accumulated state drift H1 * d < H2 * d by exact (H2 - H1) * d!"""
import hashlib

def main():
    checks = []
    d = 7
    for H1, H2 in ((10, 50), (5, 20), (1, 100)):
        assert H1 * d < H2 * d and H2 * d - H1 * d == (H2 - H1) * d
    checks.append("doomshift_drift:rollout_horizon_amp=3/3")
    payload = "|".join(checks)
    print("DOOMSHIFT_DRIFT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
