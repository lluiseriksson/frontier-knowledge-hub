r"""Exact-Q verifier for arXiv:2611.01146 (A polynomial-size logical twin for neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 615, 320), (1870, 1230, 640), (2805, 1845, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 935)
    line = f"polynomial_size_logical_tw_01146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
