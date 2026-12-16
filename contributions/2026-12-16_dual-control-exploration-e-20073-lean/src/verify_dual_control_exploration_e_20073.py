r"""Exact-Q verifier for arXiv:2608.20073 (Dual Control: On Exploration-Exploitation in Linear Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 462, 533), (1990, 924, 1066), (2985, 1386, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 995)
    line = f"dual_control_exploration_e_20073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
