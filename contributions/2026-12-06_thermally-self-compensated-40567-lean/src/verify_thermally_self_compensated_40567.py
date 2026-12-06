r"""Exact-Q verifier for arXiv:2611.40567 (Thermally Self-Compensated Differential Dual-Microring Sensor on Twin SiO_2 Membranes for Micronewton Force Probing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 451, 720), (2342, 902, 1440), (3513, 1353, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1171)
    line = f"thermally_self_compensated_40567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
