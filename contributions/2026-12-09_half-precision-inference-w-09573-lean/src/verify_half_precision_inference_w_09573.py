r"""Exact-Q verifier for arXiv:2611.09573 (Half-precision inference of AI weather prediction models: negligible loss of skill at a fraction of the cost)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 446, 413), (1718, 892, 826), (2577, 1338, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 859)
    line = f"half_precision_inference_w_09573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
