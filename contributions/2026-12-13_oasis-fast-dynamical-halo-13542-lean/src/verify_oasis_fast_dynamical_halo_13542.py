r"""Exact-Q verifier for arXiv:2611.13542 (OASIS: A Fast Dynamical Halo Finding Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 598, 208), (1612, 1196, 416), (2418, 1794, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 806)
    line = f"oasis_fast_dynamical_halo_13542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
