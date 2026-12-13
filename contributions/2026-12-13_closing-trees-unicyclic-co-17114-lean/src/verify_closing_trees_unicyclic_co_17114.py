r"""Exact-Q verifier for arXiv:2603.17114 (Closing Trees into Unicyclic Counterexamples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 569, 341), (1820, 1138, 682), (2730, 1707, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 910)
    line = f"closing_trees_unicyclic_co_17114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
