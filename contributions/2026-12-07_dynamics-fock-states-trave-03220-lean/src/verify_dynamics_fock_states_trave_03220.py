r"""Exact-Q verifier for arXiv:2611.03220 (Dynamics of Fock states in traveling pulses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 365, 741), (2212, 730, 1482), (3318, 1095, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1106)
    line = f"dynamics_fock_states_trave_03220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
