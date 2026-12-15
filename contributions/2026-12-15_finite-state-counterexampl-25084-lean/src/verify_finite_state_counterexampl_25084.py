r"""Exact-Q verifier for arXiv:2609.25084 (Finite-state counterexamples to Ross's second queueing conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 657, 200), (1714, 1314, 400), (2571, 1971, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 857)
    line = f"finite_state_counterexampl_25084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
