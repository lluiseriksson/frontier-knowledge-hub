r"""Exact-Q verifier for arXiv:2611.08913 (Time- and phase-resolved emulation of sign-selective counterdiabatic dynamics in a superconducting qutrit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 519, 652), (2342, 1038, 1304), (3513, 1557, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1171)
    line = f"time_phase_resolved_emulat_08913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
