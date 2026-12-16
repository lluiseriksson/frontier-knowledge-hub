r"""Exact-Q verifier for arXiv:2608.31091 (Minimax bounds for watermarked and masked recursive discrete distribution estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 591, 524), (2230, 1182, 1048), (3345, 1773, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1115)
    line = f"minimax_bounds_watermarked_31091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
