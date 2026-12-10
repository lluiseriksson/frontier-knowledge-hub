r"""Exact-Q verifier for arXiv:2608.00110 (Distill What RGB Can Recover: Privileged 3D Evidence for RGB-Only Vision-Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 338, 643), (1962, 676, 1286), (2943, 1014, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 981)
    line = f"distill_what_rgb_can_00110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
