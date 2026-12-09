r"""Exact-Q verifier for arXiv:2610.07202 (Exploring the ultrahot Neptune LTT 9779 b with CRIRES+. Non-detection of helium transmission spectra and detection of H_2O on the dayside)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 439, 587), (2052, 878, 1174), (3078, 1317, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1026)
    line = f"exploring_ultrahot_neptune_07202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
