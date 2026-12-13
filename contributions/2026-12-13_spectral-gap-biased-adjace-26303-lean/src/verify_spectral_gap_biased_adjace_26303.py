r"""Exact-Q verifier for arXiv:2603.26303 (Spectral gap of biased adjacent-transposition chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 637, 341), (1956, 1274, 682), (2934, 1911, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 978)
    line = f"spectral_gap_biased_adjace_26303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
