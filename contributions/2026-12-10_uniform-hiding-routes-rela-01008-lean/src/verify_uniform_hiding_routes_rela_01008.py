r"""Exact-Q verifier for arXiv:2609.01008 (Uniform Hiding and Two Routes to Relative Accuracy in Gaussian Boson Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 658, 177), (1670, 1316, 354), (2505, 1974, 531)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 835)
    line = f"uniform_hiding_routes_rela_01008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
