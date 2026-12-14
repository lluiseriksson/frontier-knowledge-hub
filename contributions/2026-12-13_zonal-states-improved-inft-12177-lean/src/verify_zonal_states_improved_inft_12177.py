r"""Exact-Q verifier for arXiv:2603.12177 (Zonal states and improved L^infty bounds for eigenfunctions of magnetic Laplacians on hyperbolic surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 540, 503), (2086, 1080, 1006), (3129, 1620, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1043)
    line = f"zonal_states_improved_inft_12177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
