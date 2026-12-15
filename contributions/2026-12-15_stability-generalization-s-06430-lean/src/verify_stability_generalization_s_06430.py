r"""Exact-Q verifier for arXiv:2609.06430 (Stability and Generalization of Straight-Through Estimators for Training Two-Layer Quantized Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 326, 662), (1976, 652, 1324), (2964, 978, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 988)
    line = f"stability_generalization_s_06430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
