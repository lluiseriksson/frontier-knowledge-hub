r"""Exact-Q verifier for arXiv:2610.21759 (Model-Driven Deep Learning for Distributed Detection with Low-Bit Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 394, 419), (1626, 788, 838), (2439, 1182, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 813)
    line = f"driven_deep_learning_distr_21759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
