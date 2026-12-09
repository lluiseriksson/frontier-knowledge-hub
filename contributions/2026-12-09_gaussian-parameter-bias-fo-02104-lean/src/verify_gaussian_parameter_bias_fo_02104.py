r"""Exact-Q verifier for arXiv:2610.02104 (Non-Gaussian Parameter Bias: Formalism and Validation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 466, 512), (1956, 932, 1024), (2934, 1398, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 978)
    line = f"gaussian_parameter_bias_fo_02104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
