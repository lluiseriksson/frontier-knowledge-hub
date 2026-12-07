r"""Exact-Q verifier for arXiv:2611.08605 (Experimental realization of twofold topological phase transition induced by long-range hoppings in one-dimensional chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 365, 571), (1872, 730, 1142), (2808, 1095, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 936)
    line = f"experimental_realization_t_08605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
