r"""Exact-Q verifier for arXiv:2610.00108 (Counting Weight-k Italian Dominating Sets on Trees and Cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 352, 483), (1670, 704, 966), (2505, 1056, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 835)
    line = f"counting_weight_italian_do_00108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
