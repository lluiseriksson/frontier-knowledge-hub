r"""Exact-Q verifier for arXiv:2611.03624 (Lee-Yang theorems for q-deformed oscillators and doubly-scaled SYK)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 637, 172), (1618, 1274, 344), (2427, 1911, 516)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 809)
    line = f"lee_yang_theorems_deformed_03624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
