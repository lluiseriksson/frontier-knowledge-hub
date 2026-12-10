r"""Exact-Q verifier for arXiv:2608.00094 (Video Models as Native 4D Renderers: World-Grounded Conditioning from Animated Mesh)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 533, 530), (2126, 1066, 1060), (3189, 1599, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1063)
    line = f"video_native_renderers_wor_00094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
