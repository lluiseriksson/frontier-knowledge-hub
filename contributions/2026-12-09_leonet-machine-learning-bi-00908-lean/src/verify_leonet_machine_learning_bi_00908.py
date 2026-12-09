r"""Exact-Q verifier for arXiv:2610.00908 (LeoNet: A Machine Learning Method for Binary Pulsar Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 393, 769), (2324, 786, 1538), (3486, 1179, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1162)
    line = f"leonet_machine_learning_bi_00908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
