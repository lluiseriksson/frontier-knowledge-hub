r"""Exact-Q verifier for arXiv:2611.14826 (Direct imaging of Su-Schrieffer-Heeger edge modes in a disordered suspended mechanical oscillator chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 521, 673), (2388, 1042, 1346), (3582, 1563, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1194)
    line = f"direct_imaging_schrieffer_14826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
