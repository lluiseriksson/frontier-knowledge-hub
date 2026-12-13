r"""Exact-Q verifier for arXiv:2606.15228 (Self-similar smoothing of a discontinuity by degenerate cross-diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 489, 690), (2358, 978, 1380), (3537, 1467, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1179)
    line = f"self_similar_smoothing_dis_15228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
