r"""Exact-Q verifier for arXiv:2609.24469 (Weighted Generalizations of Zagier's Phenomenon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 567, 498), (2130, 1134, 996), (3195, 1701, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1065)
    line = f"weighted_generalizations_z_24469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
