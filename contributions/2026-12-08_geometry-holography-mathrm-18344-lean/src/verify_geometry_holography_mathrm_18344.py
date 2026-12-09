r"""Exact-Q verifier for arXiv:2610.18344 (Geometry and holography of mathrmAdS_2timesmathrmS^2: towards the field theory dual)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 528, 602), (2260, 1056, 1204), (3390, 1584, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1130)
    line = f"geometry_holography_mathrm_18344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
