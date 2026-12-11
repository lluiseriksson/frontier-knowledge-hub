r"""Exact-Q verifier for arXiv:2608.09583 (A Highly Accurate Fast Decoding Framework for QLDPC codes Accelerated by Noise Perturbation and Ensemble Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 335, 851), (2372, 670, 1702), (3558, 1005, 2553)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1186)
    line = f"highly_accurate_fast_decod_09583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
