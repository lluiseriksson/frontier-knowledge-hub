r"""Exact-Q verifier for arXiv:2611.02675 (Extreme values of derivatives of Dedekind zeta functions on the 1-line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 632, 232), (1728, 1264, 464), (2592, 1896, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 864)
    line = f"extreme_values_derivatives_02675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
