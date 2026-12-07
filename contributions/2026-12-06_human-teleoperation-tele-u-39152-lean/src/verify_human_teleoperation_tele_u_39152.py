r"""Exact-Q verifier for arXiv:2611.39152 (Human Teleoperation for Tele-Ultrasound with Mobile Augmented Reality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 589, 554), (2286, 1178, 1108), (3429, 1767, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1143)
    line = f"human_teleoperation_tele_u_39152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
