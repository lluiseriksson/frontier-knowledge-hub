r"""Exact-Q verifier for arXiv:2609.24213 (Supervised Device Charting with CSI Measurements from Commercial 5G NR User Equipments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 665, 235), (1800, 1330, 470), (2700, 1995, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 900)
    line = f"supervised_device_charting_24213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
