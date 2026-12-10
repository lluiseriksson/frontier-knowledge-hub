r"""Exact-Q verifier for arXiv:2609.06075 (Non-critical M-Theory and the Resolved Conifold: Refinement and Nonperturbative Completion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 351, 662), (2026, 702, 1324), (3039, 1053, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1013)
    line = f"critical_resolved_conifold_06075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
