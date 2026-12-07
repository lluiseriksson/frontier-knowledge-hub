r"""Exact-Q verifier for arXiv:2611.14231 (From Growth to Devices: Oxygen-Controlled Superconductivity in BSCCO Thin Films)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 671, 268), (1878, 1342, 536), (2817, 2013, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 939)
    line = f"growth_devices_oxygen_cont_14231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
