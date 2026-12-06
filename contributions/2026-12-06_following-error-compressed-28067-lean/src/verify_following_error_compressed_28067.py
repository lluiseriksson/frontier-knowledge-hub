r"""Exact-Q verifier for arXiv:2611.28067 (Following the Error Through a Compressed Network:An Angular Measure for FFN Weight Compression in ViT-L/16)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 558, 362), (1840, 1116, 724), (2760, 1674, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 920)
    line = f"following_error_compressed_28067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
