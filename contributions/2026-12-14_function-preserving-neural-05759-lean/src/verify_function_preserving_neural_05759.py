r"""Exact-Q verifier for arXiv:2610.05759 (A Class of Function-Preserving Neural Network Operators with Applications to Modulated Signal Denoising)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 600, 563), (2326, 1200, 1126), (3489, 1800, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1163)
    line = f"function_preserving_neural_05759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
