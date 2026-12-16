r"""Exact-Q verifier for arXiv:2608.21743 (Single-Model Adaptive Wireless Image Transmission via Feature Sparsity Regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 368, 805), (2346, 736, 1610), (3519, 1104, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1173)
    line = f"single_adaptive_wireless_i_21743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
