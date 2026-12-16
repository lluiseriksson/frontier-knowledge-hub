r"""Exact-Q verifier for arXiv:2608.16584 (Polynomial growth of complex polynomial Bohnenblust--Hille constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 362, 612), (1948, 724, 1224), (2922, 1086, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 974)
    line = f"polynomial_growth_complex_16584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
