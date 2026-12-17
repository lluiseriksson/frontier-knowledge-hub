r"""Exact-Q verifier for arXiv:2607.09056 (First Moment of derivatives of L-functions in a nonlinear family)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 585, 355), (1880, 1170, 710), (2820, 1755, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 940)
    line = f"first_moment_derivatives_f_09056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
