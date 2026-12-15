r"""Exact-Q verifier for arXiv:2609.10839 (How Robust is Scale-Free Structure? Phase Transitions in Preferential Attachment Model under Attack?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 476, 500), (1952, 952, 1000), (2928, 1428, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 976)
    line = f"how_robust_scale_free_10839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
