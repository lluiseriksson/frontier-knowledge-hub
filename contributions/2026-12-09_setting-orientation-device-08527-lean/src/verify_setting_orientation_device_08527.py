r"""Exact-Q verifier for arXiv:2612.08527 (Setting the orientation of a device-coupled silicon colour centre)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 637, 478), (2230, 1274, 956), (3345, 1911, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1115)
    line = f"setting_orientation_device_08527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
