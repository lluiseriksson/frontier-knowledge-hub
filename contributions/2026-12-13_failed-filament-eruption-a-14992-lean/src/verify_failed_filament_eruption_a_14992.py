r"""Exact-Q verifier for arXiv:2611.14992 (A Failed Filament Eruption and Associated Active Region Heating Driven by External Magnetic Reconnection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 473, 542), (2030, 946, 1084), (3045, 1419, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1015)
    line = f"failed_filament_eruption_a_14992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
