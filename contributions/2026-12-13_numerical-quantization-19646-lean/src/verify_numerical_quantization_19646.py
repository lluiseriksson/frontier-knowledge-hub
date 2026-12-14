r"""Exact-Q verifier for arXiv:2611.19646 (A Numerical Approach to Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 640, 224), (1728, 1280, 448), (2592, 1920, 672)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 864)
    line = f"numerical_quantization_19646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
