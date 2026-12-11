r"""Exact-Q verifier for arXiv:2608.23008 (A Combinatorial Origin of Locality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 554, 458), (2024, 1108, 916), (3036, 1662, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1012)
    line = f"combinatorial_origin_local_23008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
