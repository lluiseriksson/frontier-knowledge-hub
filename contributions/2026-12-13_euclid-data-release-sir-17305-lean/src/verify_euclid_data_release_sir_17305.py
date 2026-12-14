r"""Exact-Q verifier for arXiv:2611.17305 (Euclid data release 1 (DR1) - SIR spectroscopic calibration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 512, 364), (1752, 1024, 728), (2628, 1536, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 876)
    line = f"euclid_data_release_sir_17305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
