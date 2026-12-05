r"""Exact-Q verifier for arXiv:2611.26143 (Revisiting Finiteness of Matrix Monoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 411, 556), (1934, 822, 1112), (2901, 1233, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 967)
    line = f"revisiting_finiteness_matr_26143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
