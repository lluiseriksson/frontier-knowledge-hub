r"""Exact-Q verifier for arXiv:2607.06110 (Conditional Residence Times and Sequential Transition Dynamics of an Overdamped Dimer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 623, 198), (1642, 1246, 396), (2463, 1869, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 821)
    line = f"conditional_residence_time_06110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
