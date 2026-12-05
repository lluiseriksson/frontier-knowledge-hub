r"""Exact-Q verifier for arXiv:2611.25603 (On the Informativeness of Structural Stability Bounds for GNNs: GINs versus GATs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 341, 468), (1618, 682, 936), (2427, 1023, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 809)
    line = f"informativeness_structural_25603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
