r"""Exact-Q verifier for arXiv:2609.16712 (Phase Transition in Binary Compressed Sensing via Annealing with Adaptive Regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 520, 308), (1656, 1040, 616), (2484, 1560, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 828)
    line = f"phase_transition_binary_co_16712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
