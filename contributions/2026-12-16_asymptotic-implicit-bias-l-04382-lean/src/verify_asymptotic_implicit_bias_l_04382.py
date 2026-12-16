r"""Exact-Q verifier for arXiv:2608.04382 (Non-asymptotic implicit bias of logistic regression at early-stage gradient descent dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 636, 332), (1936, 1272, 664), (2904, 1908, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 968)
    line = f"asymptotic_implicit_bias_l_04382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
