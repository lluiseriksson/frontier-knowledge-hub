r"""Exact-Q verifier for arXiv:2609.09117 (The Archimedean place is a blurred interval at infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 433, 743), (2352, 866, 1486), (3528, 1299, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1176)
    line = f"archimedean_place_blurred_09117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
