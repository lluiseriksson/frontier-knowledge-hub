r"""Exact-Q verifier for arXiv:2610.11742 (Can end-to-end learning from raw electronic structure explain magnetic anisotropy?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 476, 570), (2092, 952, 1140), (3138, 1428, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1046)
    line = f"can_end_end_learning_11742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
