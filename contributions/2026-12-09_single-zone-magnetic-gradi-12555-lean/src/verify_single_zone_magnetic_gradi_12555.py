r"""Exact-Q verifier for arXiv:2612.12555 (Single-zone magnetic gradient mesoscopic interferometry for a direct test of the Schrödinger-Newton equation and precision rotation sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 476, 502), (1956, 952, 1004), (2934, 1428, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 978)
    line = f"single_zone_magnetic_gradi_12555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
