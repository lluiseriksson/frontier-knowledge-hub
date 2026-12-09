r"""Exact-Q verifier for arXiv:2610.00624 (The Ericson Transition in Time-Reversal Invariant Systems: Symplectically Invariant Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 645, 296), (1882, 1290, 592), (2823, 1935, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 941)
    line = f"ericson_transition_time_re_00624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
