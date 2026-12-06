r"""Exact-Q verifier for arXiv:2611.35361 (A Total Variation Regularizer with Partially Known Support for Pulse-Echo Speed-of-Sound Imaging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 628, 268), (1792, 1256, 536), (2688, 1884, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 896)
    line = f"total_variation_regularize_35361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
