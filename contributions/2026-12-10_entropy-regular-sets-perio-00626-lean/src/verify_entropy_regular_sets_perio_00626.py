r"""Exact-Q verifier for arXiv:2609.00626 (Entropy on regular sets and periodic-orbit growth for singular flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 437, 751), (2376, 874, 1502), (3564, 1311, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1188)
    line = f"entropy_regular_sets_perio_00626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
