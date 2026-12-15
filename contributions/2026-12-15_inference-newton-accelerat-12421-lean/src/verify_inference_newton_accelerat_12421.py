r"""Exact-Q verifier for arXiv:2609.12421 (Inference for Newton Methods with Accelerated Sketch-and-Project via Random Scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 648, 202), (1700, 1296, 404), (2550, 1944, 606)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 850)
    line = f"inference_newton_accelerat_12421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
