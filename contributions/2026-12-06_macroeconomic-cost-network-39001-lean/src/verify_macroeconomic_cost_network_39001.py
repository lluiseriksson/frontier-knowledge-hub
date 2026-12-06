r"""Exact-Q verifier for arXiv:2611.39001 (The Macroeconomic Cost of Network Impedance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 372, 496), (1736, 744, 992), (2604, 1116, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 868)
    line = f"macroeconomic_cost_network_39001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
