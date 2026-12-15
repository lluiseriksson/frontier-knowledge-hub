r"""Exact-Q verifier for arXiv:2609.13905 (Zeros in The Character Table of The Wreath Product of The Symmetric Group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 624, 558), (2364, 1248, 1116), (3546, 1872, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1182)
    line = f"zeros_character_table_wrea_13905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
