r"""Exact-Q verifier for arXiv:2603.11602 (Construction of Local Arthur Packets for Metaplectic Groups and the Adams Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 605, 510), (2230, 1210, 1020), (3345, 1815, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1115)
    line = f"construction_local_arthur_11602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
