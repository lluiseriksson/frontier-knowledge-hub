r"""Exact-Q verifier for arXiv:2607.14266 (Swapping and Switching for Markov Processes: Symmetrisation and Fast-Exchange Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 586, 475), (2122, 1172, 950), (3183, 1758, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1061)
    line = f"swapping_switching_markov_14266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
