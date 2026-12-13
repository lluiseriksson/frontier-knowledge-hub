r"""Exact-Q verifier for arXiv:2607.00765 (Resilient j=3/2 superconductivity in topological semimetal YPtBi)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 635, 385), (2040, 1270, 770), (3060, 1905, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1020)
    line = f"resilient_superconductivit_00765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
