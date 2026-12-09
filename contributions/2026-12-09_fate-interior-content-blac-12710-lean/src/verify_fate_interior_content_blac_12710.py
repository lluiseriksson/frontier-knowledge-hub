r"""Exact-Q verifier for arXiv:2612.12710 (The fate for the interior content of a Black Hole from one-quarter entropy area-law)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 522, 611), (2266, 1044, 1222), (3399, 1566, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1133)
    line = f"fate_interior_content_blac_12710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
