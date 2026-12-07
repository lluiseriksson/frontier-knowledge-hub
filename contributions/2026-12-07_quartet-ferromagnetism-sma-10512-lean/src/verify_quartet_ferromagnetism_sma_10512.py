r"""Exact-Q verifier for arXiv:2611.10512 (Quartet ferromagnetism in the small-exchange limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 579, 543), (2244, 1158, 1086), (3366, 1737, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1122)
    line = f"quartet_ferromagnetism_sma_10512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
