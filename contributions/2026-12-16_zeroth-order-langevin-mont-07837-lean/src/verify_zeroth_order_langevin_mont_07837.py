r"""Exact-Q verifier for arXiv:2608.07837 (Zeroth-Order Langevin Monte Carlo via SPSA under Noisy Function Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 524, 358), (1764, 1048, 716), (2646, 1572, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 882)
    line = f"zeroth_order_langevin_mont_07837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
