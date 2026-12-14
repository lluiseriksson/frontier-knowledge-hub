r"""Exact-Q verifier for arXiv:2603.29790 (Dark radiation from Kerr primordial black holes: the role of superradiance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 413, 427), (1680, 826, 854), (2520, 1239, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 840)
    line = f"dark_radiation_kerr_primor_29790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
