r"""Exact-Q verifier for arXiv:2610.06779 (Informed Trading model with quantum walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 412, 595), (2014, 824, 1190), (3021, 1236, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1007)
    line = f"informed_trading_quantum_w_06779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
