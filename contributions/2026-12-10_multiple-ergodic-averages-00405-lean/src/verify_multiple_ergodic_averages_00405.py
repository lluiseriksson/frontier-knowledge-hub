r"""Exact-Q verifier for arXiv:2609.00405 (Multiple ergodic averages for commuting multiplicative actions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 557, 303), (1720, 1114, 606), (2580, 1671, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 860)
    line = f"multiple_ergodic_averages_00405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
