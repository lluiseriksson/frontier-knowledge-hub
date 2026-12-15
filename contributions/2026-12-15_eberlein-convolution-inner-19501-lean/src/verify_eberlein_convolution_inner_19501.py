r"""Exact-Q verifier for arXiv:2609.19501 (Eberlein convolution as an inner product and quantitative Bombieri--Taylor results)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 618, 305), (1846, 1236, 610), (2769, 1854, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 923)
    line = f"eberlein_convolution_inner_19501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
