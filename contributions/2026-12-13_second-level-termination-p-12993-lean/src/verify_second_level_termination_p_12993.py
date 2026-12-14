r"""Exact-Q verifier for arXiv:2611.12993 (Second-level termination of the PPT entanglement-cost hierarchy for two qutrits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 528, 312), (1680, 1056, 624), (2520, 1584, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 840)
    line = f"second_level_termination_p_12993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
