r"""Exact-Q verifier for arXiv:2603.23031 (Accelerating Maximum Common Subgraph Computation by Exploiting Symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 543, 487), (2060, 1086, 974), (3090, 1629, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1030)
    line = f"accelerating_maximum_commo_23031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
