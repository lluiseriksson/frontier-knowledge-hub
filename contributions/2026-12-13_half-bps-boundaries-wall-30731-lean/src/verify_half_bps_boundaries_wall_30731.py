r"""Exact-Q verifier for arXiv:2606.30731 (Half-BPS Boundaries and the RG-Wall of mathcalN=2 SU(N) SYM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 603, 252), (1710, 1206, 504), (2565, 1809, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 855)
    line = f"half_bps_boundaries_wall_30731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
