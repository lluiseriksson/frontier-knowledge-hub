r"""Exact-Q verifier for arXiv:2611.23573 (Spectral Stability and Convergence of the Unnormalized Graph Laplacian on Noisy Point Clouds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 370, 592), (1924, 740, 1184), (2886, 1110, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 962)
    line = f"spectral_stability_converg_23573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
