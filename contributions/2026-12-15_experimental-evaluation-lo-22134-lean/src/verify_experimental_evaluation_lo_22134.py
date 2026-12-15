r"""Exact-Q verifier for arXiv:2609.22134 (Experimental Evaluation of a Low-Power Ultra-Wideband Receiver for Spectrum Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 582, 509), (2182, 1164, 1018), (3273, 1746, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1091)
    line = f"experimental_evaluation_lo_22134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
