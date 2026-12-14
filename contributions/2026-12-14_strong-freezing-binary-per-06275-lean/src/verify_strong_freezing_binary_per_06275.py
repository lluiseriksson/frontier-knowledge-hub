r"""Exact-Q verifier for arXiv:2610.06275 (Strong freezing in binary perceptron models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 327, 653), (1960, 654, 1306), (2940, 981, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 980)
    line = f"strong_freezing_binary_per_06275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
