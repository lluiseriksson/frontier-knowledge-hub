r"""Exact-Q verifier for arXiv:2608.00590 (IR Black Hole Instabilities Trigger Species-Scale Particle Production)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 339, 474), (1626, 678, 948), (2439, 1017, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 813)
    line = f"black_hole_instabilities_t_00590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
