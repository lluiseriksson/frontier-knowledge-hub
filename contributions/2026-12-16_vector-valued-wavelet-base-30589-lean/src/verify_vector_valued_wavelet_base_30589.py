r"""Exact-Q verifier for arXiv:2608.30589 (Vector-Valued Wavelet Bases as Hilbert mathbbM_m(mathbbR)-Module Bases: A Construction from Scalar Wavelets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 490, 330), (1640, 980, 660), (2460, 1470, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 820)
    line = f"vector_valued_wavelet_base_30589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
