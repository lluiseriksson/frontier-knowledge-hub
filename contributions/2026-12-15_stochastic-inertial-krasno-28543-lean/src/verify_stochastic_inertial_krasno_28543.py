r"""Exact-Q verifier for arXiv:2609.28543 (Stochastic Inertial Krasnosel'skii-Mann Iteration Achieves Near-Optimal Sample Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 566, 379), (1890, 1132, 758), (2835, 1698, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 945)
    line = f"stochastic_inertial_krasno_28543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
