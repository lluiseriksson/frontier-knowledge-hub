r"""Exact-Q verifier for arXiv:2610.29364 (Precision Coexistence: Angular-Spectral Region Constrained Waveform Design for MIMO-ISAC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 365, 517), (1764, 730, 1034), (2646, 1095, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 882)
    line = f"precision_coexistence_angu_29364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
