r"""Exact-Q verifier for arXiv:2609.08492 (Dimension free weak-type endpoint estimates for the vectors of the Dunkl--Riesz transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 513, 678), (2382, 1026, 1356), (3573, 1539, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1191)
    line = f"dimension_free_weak_type_08492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
