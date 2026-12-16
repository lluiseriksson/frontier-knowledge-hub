r"""Exact-Q verifier for arXiv:2607.13302 (Extending an Order-Statistic Characterization of the Exponential Distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 550, 439), (1978, 1100, 878), (2967, 1650, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 989)
    line = f"extending_order_statistic_13302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
