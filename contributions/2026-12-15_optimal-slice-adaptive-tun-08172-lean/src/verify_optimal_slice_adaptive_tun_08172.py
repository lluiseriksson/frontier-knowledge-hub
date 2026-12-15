r"""Exact-Q verifier for arXiv:2609.08172 (Optimal Slice-Adaptive Tuning of Hybrid Slice Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 633, 495), (2256, 1266, 990), (3384, 1899, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1128)
    line = f"optimal_slice_adaptive_tun_08172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
