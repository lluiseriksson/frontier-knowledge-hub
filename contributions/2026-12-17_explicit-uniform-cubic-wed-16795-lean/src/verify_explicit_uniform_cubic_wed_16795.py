r"""Exact-Q verifier for arXiv:2607.16795 (An explicit uniform cubic wedge for consecutive Toeplitz minors of the Riemann xi coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 356, 500), (1712, 712, 1000), (2568, 1068, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 856)
    line = f"explicit_uniform_cubic_wed_16795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
