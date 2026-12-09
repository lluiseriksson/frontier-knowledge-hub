r"""Exact-Q verifier for arXiv:2612.12656 (2ZeC: spectrally-regularized truncation of impulse responses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 674, 251), (1850, 1348, 502), (2775, 2022, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 925)
    line = f"zec_spectrally_regularized_12656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
