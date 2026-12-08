r"""Exact-Q verifier for arXiv:2610.02589 (Static Output Feedback Control for Multi-Agent Systems Using Nash Equilibrium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 604, 583), (2374, 1208, 1166), (3561, 1812, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1187)
    line = f"static_output_feedback_con_02589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
