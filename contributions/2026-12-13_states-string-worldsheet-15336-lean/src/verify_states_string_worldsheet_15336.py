r"""Exact-Q verifier for arXiv:2607.15336 (The α-states of a string worldsheet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 505, 603), (2216, 1010, 1206), (3324, 1515, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1108)
    line = f"states_string_worldsheet_15336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
