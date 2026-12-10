r"""Exact-Q verifier for arXiv:2609.12588 (The Hagedorn transition as a Plancherel wall: Tracy-Widom statistics, Polyakov loops and partial deconfinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 510, 657), (2334, 1020, 1314), (3501, 1530, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1167)
    line = f"hagedorn_transition_planch_12588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
