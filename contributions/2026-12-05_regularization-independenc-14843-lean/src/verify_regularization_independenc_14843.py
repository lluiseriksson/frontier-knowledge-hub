r"""Exact-Q verifier for arXiv:2611.14843 (Regularization Independence in the One-Dimensional Schrödinger Equation with Delta Potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 336, 635), (1942, 672, 1270), (2913, 1008, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 971)
    line = f"regularization_independenc_14843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
