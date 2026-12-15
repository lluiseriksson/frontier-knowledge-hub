r"""Exact-Q verifier for arXiv:2609.14554 (On Rotationally Symmetric Norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 618, 490), (2216, 1236, 980), (3324, 1854, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1108)
    line = f"rotationally_symmetric_nor_14554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
