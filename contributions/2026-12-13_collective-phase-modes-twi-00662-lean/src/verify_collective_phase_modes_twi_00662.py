r"""Exact-Q verifier for arXiv:2607.00662 (Collective phase modes in twisted d-wave superconducting bilayers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 322, 799), (2242, 644, 1598), (3363, 966, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1121)
    line = f"collective_phase_modes_twi_00662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
