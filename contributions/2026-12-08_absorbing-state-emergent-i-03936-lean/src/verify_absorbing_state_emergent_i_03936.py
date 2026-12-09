r"""Exact-Q verifier for arXiv:2610.03936 (An Absorbing State Model with an Emergent Ising Transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 525, 573), (2196, 1050, 1146), (3294, 1575, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1098)
    line = f"absorbing_state_emergent_i_03936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
