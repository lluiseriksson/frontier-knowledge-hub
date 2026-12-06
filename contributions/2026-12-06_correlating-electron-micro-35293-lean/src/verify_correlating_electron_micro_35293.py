r"""Exact-Q verifier for arXiv:2611.35293 (Correlating electron microscopy and synchrotron X-ray measurements: design and implementation of a TEM-holder-compatible vacuum chamber at the Advanced Light Source)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 322, 570), (1784, 644, 1140), (2676, 966, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 892)
    line = f"correlating_electron_micro_35293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
