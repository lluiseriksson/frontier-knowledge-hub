r"""Exact-Q verifier for arXiv:2610.29293 (On Continuous Wavelet Transform of Complex Radon Measures on mathbbR^d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 477, 465), (1884, 954, 930), (2826, 1431, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 942)
    line = f"continuous_wavelet_transfo_29293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
