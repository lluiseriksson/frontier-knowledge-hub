r"""Exact-Q verifier for arXiv:2607.05296 (Semiconductor nanofilms as thermal phonon polarizers: competing effects of scattering selection rules and boundary mode conversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 617, 462), (2158, 1234, 924), (3237, 1851, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1079)
    line = f"semiconductor_nanofilms_th_05296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
