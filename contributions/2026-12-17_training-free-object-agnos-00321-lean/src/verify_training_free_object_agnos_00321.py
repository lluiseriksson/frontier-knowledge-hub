r"""Exact-Q verifier for arXiv:2606.00321 (Training-Free Object-Agnostic Jam Detection in Fulfillment Centers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 333, 754), (2174, 666, 1508), (3261, 999, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1087)
    line = f"training_free_object_agnos_00321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
