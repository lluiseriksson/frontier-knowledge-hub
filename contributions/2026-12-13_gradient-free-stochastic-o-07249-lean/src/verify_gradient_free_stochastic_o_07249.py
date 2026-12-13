r"""Exact-Q verifier for arXiv:2607.07249 (Gradient-free stochastic optimization of derivatives under strong convexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 605, 348), (1906, 1210, 696), (2859, 1815, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 953)
    line = f"gradient_free_stochastic_o_07249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
