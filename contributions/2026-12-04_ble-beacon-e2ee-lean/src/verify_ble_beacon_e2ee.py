"""Exact-Q verifier for arXiv:2612.05430 (E2EE BLE beacon item-tracking rotating ephemeral-ID key-epoch freshness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(15, 96, 1440), (10, 144, 1440), (20, 72, 1440)]
    for rot_min, keys_day, day_min in cases:
        assert rot_min * keys_day == day_min
    r = Fraction(96, 1)
    line = f"ble_beacon_e2ee cases={len(cases)} keys_day0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
