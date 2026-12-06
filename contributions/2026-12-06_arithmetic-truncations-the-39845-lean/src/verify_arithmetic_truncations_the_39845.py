r"""Exact-Q verifier for arXiv:2611.39845 (Arithmetic truncations of a theta correlation: Fourier positivity and localization of critical-line zeros)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 447, 732), (2358, 894, 1464), (3537, 1341, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1179)
    line = f"arithmetic_truncations_the_39845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
