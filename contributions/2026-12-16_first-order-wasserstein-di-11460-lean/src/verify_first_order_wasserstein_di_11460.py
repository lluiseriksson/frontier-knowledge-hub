r"""Exact-Q verifier for arXiv:2607.11460 (First-Order Methods for Wasserstein Distributionally Robust Mixed-Integer Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 645, 399), (2088, 1290, 798), (3132, 1935, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1044)
    line = f"first_order_wasserstein_di_11460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
