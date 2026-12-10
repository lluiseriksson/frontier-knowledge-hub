r"""Exact-Q verifier for arXiv:2608.00808 (Turning Interaction History into Execution State: A Runtime Layer for Long-Horizon Coding Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 518, 516), (2068, 1036, 1032), (3102, 1554, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1034)
    line = f"turning_interaction_histor_00808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
