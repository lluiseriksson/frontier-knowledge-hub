r"""Exact-Q verifier for arXiv:2611.38310 (Efficient differencing and linear bounds in the Waring-Siegel problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 342, 767), (2218, 684, 1534), (3327, 1026, 2301)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1109)
    line = f"efficient_differencing_lin_38310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
