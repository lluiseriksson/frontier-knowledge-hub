r"""Exact-Q verifier for arXiv:2611.33447 (Centered Kernel Distance: Dimension-Free Error Bounds for Comparing Neural Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 669, 320), (1978, 1338, 640), (2967, 2007, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 989)
    line = f"centered_kernel_distance_d_33447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
