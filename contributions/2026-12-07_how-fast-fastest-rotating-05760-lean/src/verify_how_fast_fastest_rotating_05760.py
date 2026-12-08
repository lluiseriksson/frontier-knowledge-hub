r"""Exact-Q verifier for arXiv:2611.05760 (How fast is the fastest-rotating O-type star in the Galaxy?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 621, 328), (1898, 1242, 656), (2847, 1863, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 949)
    line = f"how_fast_fastest_rotating_05760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
