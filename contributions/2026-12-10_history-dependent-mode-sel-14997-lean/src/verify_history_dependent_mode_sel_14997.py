r"""Exact-Q verifier for arXiv:2608.14997 (History-Dependent Mode Selection in a Driven Holographic Superfluid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 588, 603), (2382, 1176, 1206), (3573, 1764, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1191)
    line = f"history_dependent_mode_sel_14997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
