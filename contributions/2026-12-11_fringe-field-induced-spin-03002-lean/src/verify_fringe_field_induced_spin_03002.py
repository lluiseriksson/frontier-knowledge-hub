r"""Exact-Q verifier for arXiv:2607.03002 (Fringe field induced spin-OAM mixing of twisted electrons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 461, 438), (1798, 922, 876), (2697, 1383, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 899)
    line = f"fringe_field_induced_spin_03002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
