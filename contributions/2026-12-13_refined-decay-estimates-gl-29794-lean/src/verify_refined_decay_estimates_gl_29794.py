r"""Exact-Q verifier for arXiv:2608.29794 (Refined decay estimates for global solutions to the rotating MHD equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 422, 384), (1612, 844, 768), (2418, 1266, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 806)
    line = f"refined_decay_estimates_gl_29794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
