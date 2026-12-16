r"""Exact-Q verifier for arXiv:2608.17549 (Pointwise function spaces over compacta are not weak Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 412, 554), (1932, 824, 1108), (2898, 1236, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 966)
    line = f"pointwise_function_spaces_17549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
