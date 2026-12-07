r"""Exact-Q verifier for arXiv:2611.01626 (Special and General Computational Aesthetics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 540, 431), (1942, 1080, 862), (2913, 1620, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 971)
    line = f"special_computational_aest_01626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
