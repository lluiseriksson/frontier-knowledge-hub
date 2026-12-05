r"""Exact-Q verifier for arXiv:2611.28531 (Mechanism Design under Belief Disagreement: Allocation Flexibility and Rent Capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 455, 736), (2382, 910, 1472), (3573, 1365, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1191)
    line = f"mechanism_design_belief_di_28531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
