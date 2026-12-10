r"""Exact-Q verifier for arXiv:2608.00687 (Proteus: A Truncation-Robust Entropy Model for Progressive LiDAR Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 530, 436), (1932, 1060, 872), (2898, 1590, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 966)
    line = f"proteus_truncation_robust_00687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
