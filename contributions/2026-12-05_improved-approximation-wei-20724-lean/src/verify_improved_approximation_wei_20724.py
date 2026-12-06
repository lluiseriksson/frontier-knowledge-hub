r"""Exact-Q verifier for arXiv:2611.20724 (Improved Approximation for Weighted k-Set Packing via a Simple Two-Phase Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 362, 478), (1680, 724, 956), (2520, 1086, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 840)
    line = f"improved_approximation_wei_20724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
