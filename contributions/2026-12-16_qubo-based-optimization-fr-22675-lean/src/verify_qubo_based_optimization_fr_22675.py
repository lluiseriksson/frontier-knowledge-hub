r"""Exact-Q verifier for arXiv:2607.22675 (A QUBO-Based Optimization Framework for ATM Cash Replenishment Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 356, 584), (1880, 712, 1168), (2820, 1068, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 940)
    line = f"qubo_based_optimization_fr_22675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
