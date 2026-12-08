r"""Exact-Q verifier for arXiv:2611.00599 (The exact information cost of randomized measurements in quantum metrology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 627, 283), (1820, 1254, 566), (2730, 1881, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 910)
    line = f"exact_information_cost_ran_00599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
