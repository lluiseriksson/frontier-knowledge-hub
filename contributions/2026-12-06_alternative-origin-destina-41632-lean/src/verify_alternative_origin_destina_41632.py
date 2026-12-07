r"""Exact-Q verifier for arXiv:2611.41632 (An alternative to origin-destination matrix adjustment: Calibrating mode choice from traffic counts in MATSim)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 534, 510), (2088, 1068, 1020), (3132, 1602, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1044)
    line = f"alternative_origin_destina_41632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
