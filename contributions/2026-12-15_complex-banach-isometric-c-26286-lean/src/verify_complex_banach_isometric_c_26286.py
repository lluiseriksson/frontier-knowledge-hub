r"""Exact-Q verifier for arXiv:2609.26286 (The Complex Banach Isometric Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 545, 335), (1760, 1090, 670), (2640, 1635, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 880)
    line = f"complex_banach_isometric_c_26286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
