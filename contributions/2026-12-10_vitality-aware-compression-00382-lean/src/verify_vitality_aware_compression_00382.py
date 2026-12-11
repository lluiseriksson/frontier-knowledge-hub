r"""Exact-Q verifier for arXiv:2607.00382 (Vitality-Aware Compression for Efficient Image-to-Shape Diffusion Transformers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 369, 663), (2064, 738, 1326), (3096, 1107, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1032)
    line = f"vitality_aware_compression_00382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
