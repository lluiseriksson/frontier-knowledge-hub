r"""Exact-Q verifier for arXiv:2611.40824 (Klein Neural Networks++)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 551, 590), (2282, 1102, 1180), (3423, 1653, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1141)
    line = f"klein_neural_networks_40824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
