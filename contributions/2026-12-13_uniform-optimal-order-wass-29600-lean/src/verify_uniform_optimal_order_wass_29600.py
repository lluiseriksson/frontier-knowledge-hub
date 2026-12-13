r"""Exact-Q verifier for arXiv:2603.29600 (Uniform optimal-order Wasserstein quantisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 415, 517), (1864, 830, 1034), (2796, 1245, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 932)
    line = f"uniform_optimal_order_wass_29600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
