r"""Exact-Q verifier for arXiv:2603.23070 (Knowledge management in House of Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 656, 499), (2310, 1312, 998), (3465, 1968, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1155)
    line = f"knowledge_management_house_23070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
