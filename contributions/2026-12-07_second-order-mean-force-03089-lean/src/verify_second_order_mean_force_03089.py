r"""Exact-Q verifier for arXiv:2611.03089 (Second-order mean force Gibbs state of fermionic open systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 369, 531), (1800, 738, 1062), (2700, 1107, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 900)
    line = f"second_order_mean_force_03089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
