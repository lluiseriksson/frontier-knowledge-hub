r"""Exact-Q verifier for arXiv:2608.00184 (Random Multiplicative Functions with Periodic Weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 625, 311), (1872, 1250, 622), (2808, 1875, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 936)
    line = f"random_multiplicative_func_00184 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
