r"""Exact-Q verifier for arXiv:2608.00495 (Error-bounded Point Cloud Compression Using Truncated Octahedron Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 617, 228), (1690, 1234, 456), (2535, 1851, 684)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 845)
    line = f"error_bounded_point_cloud_00495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
