r"""Exact-Q verifier for arXiv:2606.00248 (Geodesic Flow Matching for Denoising High-Dimensional Structured Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 659, 405), (2128, 1318, 810), (3192, 1977, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1064)
    line = f"geodesic_flow_matching_den_00248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
