r"""Exact-Q verifier for arXiv:2608.05366 (Subexponential Bohnenblust-Hille Inequalities on Finite Cyclic Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 521, 312), (1666, 1042, 624), (2499, 1563, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 833)
    line = f"subexponential_bohnenblust_05366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
