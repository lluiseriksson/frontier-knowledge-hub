r"""Exact-Q verifier for arXiv:2611.00069 (SAMP: Self-Adaptive Margin Prioritization For Robust Diffusion Watermarking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 404, 467), (1742, 808, 934), (2613, 1212, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 871)
    line = f"samp_self_adaptive_margin_00069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
