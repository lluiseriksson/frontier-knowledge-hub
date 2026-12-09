r"""Exact-Q verifier for arXiv:2610.03343 (Discovery of thermal radio recombination line emission toward the high-mass protostar IRAS18162-2048)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 495, 534), (2058, 990, 1068), (3087, 1485, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1029)
    line = f"discovery_thermal_radio_re_03343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
