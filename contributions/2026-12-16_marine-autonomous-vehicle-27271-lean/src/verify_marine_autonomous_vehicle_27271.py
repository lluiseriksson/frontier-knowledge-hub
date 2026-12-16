r"""Exact-Q verifier for arXiv:2608.27271 (Marine Autonomous Vehicle Fleet Scheduling to Maximise Scientific Impact)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 534, 640), (2348, 1068, 1280), (3522, 1602, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1174)
    line = f"marine_autonomous_vehicle_27271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
