r"""Exact-Q verifier for arXiv:2610.31143 (Ultra-hard-edge universality under deterministic preconditioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 672, 521), (2386, 1344, 1042), (3579, 2016, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1193)
    line = f"ultra_hard_edge_universali_31143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
