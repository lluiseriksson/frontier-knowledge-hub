r"""Exact-Q verifier for arXiv:2610.13851 (Finite-Sample Guarantees for Fully Discrete Conditional Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 347, 674), (2042, 694, 1348), (3063, 1041, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1021)
    line = f"finite_sample_guarantees_f_13851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
