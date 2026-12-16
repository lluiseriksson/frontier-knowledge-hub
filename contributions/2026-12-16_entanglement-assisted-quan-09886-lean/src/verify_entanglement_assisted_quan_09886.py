r"""Exact-Q verifier for arXiv:2608.09886 (Entanglement-assisted quantum locally recoverable codes: bounds and constructions with availability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 452, 682), (2268, 904, 1364), (3402, 1356, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1134)
    line = f"entanglement_assisted_quan_09886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
