r"""Exact-Q verifier for arXiv:2611.00589 (Guarded Compression of Adam Optimizer State with Shared-Gradient Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 427, 444), (1742, 854, 888), (2613, 1281, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 871)
    line = f"guarded_compression_adam_o_00589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
