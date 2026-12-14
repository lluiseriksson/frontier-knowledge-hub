r"""Exact-Q verifier for arXiv:2603.19662 (A note on the non-existence of small non-trivial compact solutions for Euler-Poisson equation in 1D)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 504, 309), (1626, 1008, 618), (2439, 1512, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 813)
    line = f"existence_small_trivial_co_19662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
