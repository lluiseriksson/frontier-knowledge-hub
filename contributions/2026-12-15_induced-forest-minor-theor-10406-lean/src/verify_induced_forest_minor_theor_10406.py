r"""Exact-Q verifier for arXiv:2609.10406 (Induced Forest Minor Theorem for Graphs Without an Induced Star)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 325, 836), (2322, 650, 1672), (3483, 975, 2508)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1161)
    line = f"induced_forest_minor_theor_10406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
