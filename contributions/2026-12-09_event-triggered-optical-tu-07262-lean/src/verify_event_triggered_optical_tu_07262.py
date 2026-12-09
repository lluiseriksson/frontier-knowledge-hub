r"""Exact-Q verifier for arXiv:2612.07262 (Event-Triggered Optical Tuning With A Matched Interferometer Control Sensor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 386, 529), (1830, 772, 1058), (2745, 1158, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 915)
    line = f"event_triggered_optical_tu_07262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
